from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

# Load documents
documents = []

for file in ["data/faq.txt", "data/manuals.txt"]:
    with open(file, "r", encoding="utf-8") as f:

        content = f.read()

        chunks = content.split("\n\n")

        documents.extend(chunks)

# Embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Vector Database
db = Chroma.from_texts(
    texts=documents,
    embedding=embeddings,
)

# Search Function
def rag_search(query):

    docs = db.similarity_search(
        query,
        k=1
    )

    return "\n\n".join(
        [doc.page_content for doc in docs]
    )