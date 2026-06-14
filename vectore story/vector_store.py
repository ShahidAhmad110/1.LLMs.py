from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

# Load environment variables
load_dotenv()

# Create documents
docs = [
    Document(
        page_content="Virat Kohli is one of the most successful and consistent batsmen in IPL history.",
        metadata={"team": "Royal Challengers Bangalore"}
    ),
    Document(
        page_content="Rohit Sharma is the most successful captain in IPL history, leading Mumbai Indians to five titles.",
        metadata={"team": "Mumbai Indians"}
    ),
    Document(
        page_content="MS Dhoni, famously known as Captain Cool, has led Chennai Super Kings to multiple IPL titles.",
        metadata={"team": "Chennai Super Kings"}
    ),
    Document(
        page_content="Jasprit Bumrah is one of the best fast bowlers in T20 cricket.",
        metadata={"team": "Mumbai Indians"}
    ),
    Document(
        page_content="Ravindra Jadeja is a dynamic all-rounder who contributes with both bat and ball.",
        metadata={"team": "Chennai Super Kings"}
    )
]

# Create embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2")
# Create vector store
vector_store = Chroma(
    collection_name="ipl_players",
    embedding_function=embeddings,
    persist_directory="./chroma_db"
)

# Add documents
vector_store.add_documents(docs)

print("Documents added successfully!")

# Show number of documents
print("Document Count:", vector_store._collection.count())

# Similarity search
results = vector_store.similarity_search(
    query="Who is a bowler?",
    k=2
)

print("\nTop Matching Documents:")
for doc in results:
    print(doc.page_content)

# Similarity search with score
results_with_score = vector_store.similarity_search_with_score(
    query="Who is a bowler?",
    k=2
)

print("\nResults With Scores:")
for doc, score in results_with_score:
    print(f"Score: {score}")
    print(doc.page_content)
    print("-" * 50)

# Metadata filtering
filtered_docs = vector_store.similarity_search(
    query="",
    filter={"team": "Chennai Super Kings"}
)

print("\nCSK Players:")
for doc in filtered_docs:
    print(doc.page_content)

# Get all stored data
all_data = vector_store.get()

print("\nStored IDs:")
print(all_data["ids"])