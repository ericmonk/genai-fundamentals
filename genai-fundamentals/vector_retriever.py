import os
from dotenv import load_dotenv
load_dotenv()

from neo4j import GraphDatabase
from neo4j_graphrag.embeddings.openai import OpenAIEmbeddings
from neo4j_graphrag.retrievers import VectorRetriever
import pickle

# Connect to Neo4j database
driver = GraphDatabase.driver(
    os.getenv("NEO4J_URI"), 
    auth=(
        os.getenv("NEO4J_USERNAME"), 
        os.getenv("NEO4J_PASSWORD")
    )
)

# Create embedder
embedder = OpenAIEmbeddings(model="text-embedding-ada-002")

# Create retriever
retriever = VectorRetriever(
    driver,
    index_name="moviePlots",
    embedder=embedder,
    return_properties=["title", "plot"],
)

# Search for similar items
#result = retriever.search(query_text="Toys coming alive", top_k=5)
result = retriever.search(query_text="futuristic mind-bending sci-fi", top_k=5)

# Parse results
for item in result.items:
    print(item.content, item.metadata["score"])
    # print(type(item.content))
    # row = pickle.loads(item.content)
    # print(row)
    # print(f"{item.metadata["score"]} {item.content.get("title")}")
    # print(f"{item.content.get("plot")}")
    # print()

# CLose the database connection
driver.close()
