from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


sentences = [
    "I love learning Python.",
    "Python programming is interesting.",
    "I enjoy cooking food."
]

embeddings = model.encode(sentences)

for sentence, embedding in zip(sentences, embeddings):
    print("Sentence:", sentences)
    print("Vector dimensions:", len(embedding))
    print("First five values:", embedding[:5])
    print("vector dimensions:", len(embedding))
    print()

