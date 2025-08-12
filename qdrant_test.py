# from qdrant_client import QdrantClient
# from qdrant_client.models import Distance, VectorParams, PointStruct

# # 连接到本地运行的 Qdrant 实例
# client = QdrantClient(host="localhost", port=6333)

# # 创建一个 collection（如果不存在）
# collection_name = "test_collection"

# client.recreate_collection(
#     collection_name=collection_name,
#     vectors_config=VectorParams(
#         size=4,               # 向量维度（你可以改成 768, 1536 等）
#         distance=Distance.COSINE  # 相似度计算方法（也支持 EUCLID, DOT）
#     )
# )

# # 准备一些测试向量（每个向量必须有唯一 id）
# test_points = [
#     PointStruct(id=1, vector=[0.1, 0.2, 0.3, 0.4], payload={"label": "A"}),
#     PointStruct(id=2, vector=[0.9, 0.1, 0.2, 0.5], payload={"label": "B"}),
#     PointStruct(id=3, vector=[0.4, 0.4, 0.4, 0.4], payload={"label": "C"}),
# ]

# client.upsert(collection_name=collection_name, points=test_points)

# # 搜索一个查询向量
# query_vector = [0.1, 0.2, 0.3, 0.5]
# results = client.search(
#     collection_name=collection_name,
#     query_vector=query_vector,
#     limit=3 
# )

# # 打印搜索结果
# print("🔍 搜索结果:")
# for hit in results:
#     print(f"- id={hit.id}, score={hit.score:.4f}, payload={hit.payload}")


from qdrant_client import QdrantClient

client = QdrantClient(host="localhost", port=6333)
points = client.scroll(collection_name="news_articles", limit=3)[0]
for pt in points:
    print(pt.payload)
