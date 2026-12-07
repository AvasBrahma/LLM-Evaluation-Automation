#
from indexing import vector_store
from langchain.tools import tool

last_retrieved_context = []

@tool
def collecting_info(query: str) -> str:
    """
    A tool that retrieves relevant information from a vector store based on the given query.
    """
    global last_retrieved_context

    docs=vector_store.similarity_search(query, k=3)
    last_retrieved_context = [doc.page_content for doc in docs]
    return "\n\n".join(last_retrieved_context);


# vector store is the different chunks of the document that are stored in the vector store. 
# The similarity search embedds the query and check which chunks are most similar to the query.
# k3 is the number of best matches to return.