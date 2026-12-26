from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


model = SentenceTransformer("all-MiniLM-L6-v2")

requirements = [
    "Users should be able to recover forgotten passwords.",
    "Add a password reset option for customers.",
    "Customers want to pay using credit cards."
]

embeddings = model.encode(requirements)

similarity = cosine_similarity(embeddings)

print("\nSemantic Similarity Results:\n")

for i in range(len(requirements)):
    for j in range(i + 1, len(requirements)):
        print(f"Requirement {i + 1} vs {j + 1}: "
              f"{similarity[i][j]:.2f}")