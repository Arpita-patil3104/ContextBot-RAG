from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Load PDF
loader = PyPDFLoader("RAG/documents/Suraksha_Health_Shield_Policy.pdf")
documents = loader.load()

# Create chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=100
)

chunks = splitter.split_documents(documents)

# Check results
print("Total Pages:", len(documents))
print("Total Chunks:", len(chunks))
print("First Chunk:", chunks[0].page_content)

from langchain_huggingface import HuggingFaceEmbeddings

# Load embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

# Convert first chunk into vector
vector = embeddings.embed_query(chunks[0].page_content)

# Check output
print("Embedding created successfully")
print("Vector size:", len(vector))
print("First 5 values:", vector[:5])

from langchain_chroma import Chroma

# Create vector database
db = Chroma(
    collection_name="policy_clean",
    embedding_function=embeddings,
    persist_directory="chroma_db"
)

# Create unique IDs
ids = [f"policy_{i}" for i in range(len(chunks))]

# Store chunks and embeddings
db.add_documents(documents=chunks, ids=ids)

# Check database
print("Database created successfully")
print("Total stored chunks:", len(db.get()["ids"]))

