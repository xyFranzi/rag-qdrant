import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.chains import RetrievalQA
from langchain_community.vectorstores import Qdrant
from qdrant_client import QdrantClient

# 加载 API Key
load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# 初始化 embedding 模型（1536维）
embedding_model = OpenAIEmbeddings(model="text-embedding-3-small", api_key=OPENAI_API_KEY)

# 连接 Qdrant 向量数据库
qdrant = Qdrant(
    client=QdrantClient(host="localhost", port=6333),
    collection_name="news_articles",
    embeddings=embedding_model,
)

# 设置检索器
retriever = qdrant.as_retriever(search_kwargs={"k": 3})

# 设置 GPT 作为回答模型
llm = ChatOpenAI(model="gpt-4", temperature=0.2, api_key=OPENAI_API_KEY)

# 构建 LangChain QA Chain
qa_chain = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever,
    chain_type="stuff",  # 也可以试 "map_reduce", "refine"
    return_source_documents=True
)

# 运行示例
if __name__ == "__main__":
    question = input("请输入你的问题：\n")
    result = qa_chain.invoke({"query": question})

    print("\n回答：")
    print(result["result"])

    print("\n来源片段：")
    for doc in result["source_documents"]:
        print(f"- [{doc.metadata.get('title')}] {doc.metadata.get('url')}")
