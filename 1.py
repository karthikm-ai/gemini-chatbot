from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

sentences = [
    "I love learning Python.",
    "Python programming is interesting.",
    "I enjoy cooking food."
]

# Generate vectors
embeddings = model.encode(sentences)

# Calculate pairwise similarity
similarities = cosine_similarity(embeddings)

# Display similarities
for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):
        print(sentences[i])
        print("vs.")
        print(sentences[j])
        print(f"Similarity: {similarities[i][j]:.4f}")
        print()