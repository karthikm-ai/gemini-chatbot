from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

documents = [
    "Python is a popular programming language.",
    "CNNs are used for image classification.",
    "Transformers are widely used in language models.",
    "Embeddings convert text into numerical vectors.",
    "RNNs are designed for sequential data."
]

# Convert documents into embeddings
document_embeddings = model.encode(documents)

# User's search query
query = "How can I represent text as numbers?"

# Convert the query into an embedding
query_embedding = model.encode([query])

# Compare the query against the documents
scores = cosine_similarity(
    query_embedding,
    document_embeddings
)[0]

# Rank documents by similarity
ranked_indices = scores.argsort()[::-1]

print("Search results:")

for index in ranked_indices[:3]:
    print(f"Score: {scores[index]:.4f}")
    print("Document:", documents[index])
    print()