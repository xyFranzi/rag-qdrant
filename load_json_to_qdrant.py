import json
from uuid import uuid4
from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct, Distance, VectorParams
from openai import OpenAI
from openai import OpenAIError
import os
from dotenv import load_dotenv

# 配置 Qdrant 和 OpenAI
client = QdrantClient(host="localhost", port=6333)

# 可选：创建 collection（若尚不存在）
# 浏览器访问：http://localhost:6333/collections
# {"result":{"collections":[{"name":"test_collection"},{"name":"news_articles"}]},"status":"ok","time":0.000009501}
collection_name = "news_articles"
if not client.collection_exists(collection_name):
    client.create_collection(
        collection_name=collection_name,
        vectors_config=VectorParams(size=1536, distance=Distance.COSINE)
    )

# 配置 OpenAI embedding

load_dotenv()  # 这句会从项目根目录下加载 .env 文件
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def get_embedding(text: str) -> list[float]:
    response = openai_client.embeddings.create(
        input=text,
        model="text-embedding-3-small"  # 或 text-embedding-3-large
    )
    return response.data[0].embedding

# 加载 JSON 数据
with open("./data/chunked_for_qdrant.json", "r", encoding="utf-8") as f:
    raw_data = json.load(f)

# 生成向量并写入 Qdrant
points = []
for item in raw_data:
    try:
        vector = get_embedding(item["text"])
        point = PointStruct(
            # id=item["id"], 
            id=str(uuid4()),  # 使用 UUID 生成唯一 ID
            vector=vector,
            payload={   # 可检索的元数据
                "text": item["text"],
                **item["metadata"]
            }
        )
        points.append(point)
    except Exception as e:
        print(f"Failed to embed or insert: {item['id']}, Error: {e}")

# 批量写入
client.upsert(collection_name=collection_name, points=points)

print(f"插入完成，共写入 {len(points)} 条记录")
