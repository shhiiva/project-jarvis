import chromadb

from rag.security import DocumentSecurity


client = chromadb.PersistentClient(
    path="./rag/database"
)


collection = client.get_or_create_collection(
    name="jarvis_memory"
)


scanner = DocumentSecurity()



def add_document(filename, content):


    if not scanner.scan(content):

        print(
            "Blocked unsafe document:",
            filename
        )

        return



    collection.add(

        documents=[content],

        ids=[filename]

    )


    print(
        "Added:",
        filename
    )



if __name__ == "__main__":


    with open(
        "documents/malicious.txt",
        "r", encoding = "utf-8"
    ) as file:

        data = file.read()



    add_document(
        "malicious",
        data
    )