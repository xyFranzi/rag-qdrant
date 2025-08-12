import os
from dotenv import load_dotenv
from openai import OpenAI
from qdrant_client import QdrantClient

# 初始化
load_dotenv()
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
qdrant_client = QdrantClient(host="localhost", port=6333)
collection_name = "news_articles"

# 用户问题向量化
def get_embedding(text: str) -> list[float]:
    response = openai_client.embeddings.create(
        input=text,
        model="text-embedding-3-small"
    )
    return response.data[0].embedding # 看看

# 检索向量数据库
def retrieve_context(query_vector, top_k=3) -> list[str]:
    results = qdrant_client.search(
        collection_name=collection_name,
        query_vector=query_vector,
        limit=top_k
    )
    return [hit.payload["text"] for hit in results]

# 生成答案（拼接成 prompt）
def generate_answer(question: str, context_chunks: list[str]) -> str:
    context = "\n---\n".join(context_chunks)
    system_prompt = (
        "Du bist ein Experte für Nachhaltigkeit und Stakeholder-Perspektiven. "
        "Nutze den folgenden Kontext, um die Frage bestmöglich zu beantworten.\n\n"
        f"Kontext:\n{context}\n\nFrage: {question}"
    )

    response = openai_client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "Du bist ein hilfreicher Assistent."},
            {"role": "user", "content": system_prompt}
        ]
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    question = input("请输入你的问题：\n")
    query_vector = get_embedding(question)
    relevant_chunks = retrieve_context(query_vector)
    answer = generate_answer(question, relevant_chunks)

    print("\n回答：")
    print(answer)
