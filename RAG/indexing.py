from dotenv import load_dotenv
from file_reader import extract_paragraphs
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_openai.embeddings import OpenAIEmbeddings

load_dotenv()

embeddings = OpenAIEmbeddings(model="text-embedding-3-large")
vector_store = InMemoryVectorStore(embeddings)

chunks = extract_paragraphs("dataFile/pdf/YourEssentialGuidetoCoffee.pdf")
vector_store.add_texts(texts=chunks)
print(f"Number of chunks added to the vector store: {len(chunks)}")