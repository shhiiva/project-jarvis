import chromadb


client = chromadb.PersistentClient(
    path="./rag/database"
)


collection = client.get_collection(
    name="jarvis_memory"
)



def search(query):


    result = collection.query(

        query_texts=[query],

        n_results=2

    )


    return result["documents"][0]