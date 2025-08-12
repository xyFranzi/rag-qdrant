# Overview

使用 Qdrant 和 OpenAI 的嵌入模型构建 RAG 系统  
Build a RAG system using Qdrant and OpenAI embedding models

项目基于 LangChain 框架，实现高效向量数据库检索和自然语言问答功能  
The project is based on the LangChain framework to enable efficient vector database retrieval and natural language Q&A functionality.  

## Features

- 使用 Qdrant 作为向量数据库存储和检索文本数据  
  Use Qdrant as a vector database to store and retrieve text data.  
- 利用 OpenAI 的嵌入模型生成高维向量表示  
  Generate high-dimensional vector representations using OpenAI embedding models.  
- 支持基于 LangChain 的问答功能  
  Support Q&A functionality based on LangChain.  
- 提供 Docker 支持，方便快速部署  
  Provide Docker support for quick and easy deployment.  

## Environment Setup

1. 确保已安装 Docker 和 Docker Compose  
   Ensure Docker and Docker Compose are installed.  
2. 在项目根目录下创建 `.env` 文件，并添加 OpenAI API 密钥：  
   Create a `.env` file in the project root directory and add your OpenAI API key:  
   ```
   OPENAI_API_KEY = "your_openai_api_key"
   ```
3. 启动 Qdrant 服务：  
   Start the Qdrant service:  
   ```sh
   docker compose up -d
   ```

## Docker 使用速查 / Docker Quick Reference

```sh
docker compose up -d # 启动方式 / Start services
```
```sh
docker compose down # 停止并删除容器实例 / Stop and remove containers
```
```sh
docker compose stop   # 暂停服务，不删除容器 / Pause services without removing containers
docker compose start  # 重新启动 / Restart services
```