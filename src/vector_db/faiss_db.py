from langchain_community.vectorstores import FAISS

def store_docs(docs, embedding_model):
    # Create FAISS vector store using Titan embeddings
    vector_store = FAISS.from_documents(docs, embedding_model)

    # Save to disk
    vector_store.save_local("src//vector_db//bedrock_faiss_index")
    print("Storing done")

def get_context(query, embedding_model):
    vector_store = FAISS.load_local(
        "src//vector_db//bedrock_faiss_index",
        embedding_model,
        allow_dangerous_deserialization=True
    )
    return vector_store.similarity_search(
        query,
        k=3,
    )