from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

texts = [
    "Warranty is 1 year.",
    "EMI available up to 24 months.",
    "Samsung TV supports Dolby Atmos."
]

db = Chroma.from_texts(
    texts,
    embeddings
)

result = db.similarity_search(
    "What is warranty?",
    k=1
)

print(result[0].page_content)