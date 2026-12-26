
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd



MODEL_NAME = "all-MiniLM-L6-v2"

# Load the model once and reuse it.
_model = None


def get_model():
    global _model

    if _model is None:
        _model = SentenceTransformer(MODEL_NAME)

    return _model


def detect_duplicates(backlog, threshold=0.70):
    """
    Find potentially duplicate backlog requirements.

    Returns pairs whose semantic similarity is at or above
    the selected threshold.
    """

    if backlog.empty or len(backlog) < 2:
        return pd.DataFrame()

    required_columns = {"id", "title", "description"}

    if not required_columns.issubset(backlog.columns):
        raise ValueError(
            "Backlog must contain id, title and description columns."
        )

    # Combine title and description for better semantic understanding.
    requirements = (
        backlog["title"].fillna("").astype(str)
        + ". "
        + backlog["description"].fillna("").astype(str)
    ).tolist()

    model = get_model()

    embeddings = model.encode(
        requirements,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    similarity_matrix = cosine_similarity(embeddings)

    duplicates = []

    for i in range(len(backlog)):
        for j in range(i + 1, len(backlog)):

            score = float(similarity_matrix[i][j])

            if score >= threshold:

                duplicates.append({
                    "Requirement ID 1": backlog.iloc[i]["id"],
                    "Requirement 1": backlog.iloc[i]["title"],
                    "Requirement ID 2": backlog.iloc[j]["id"],
                    "Requirement 2": backlog.iloc[j]["title"],
                    "Similarity": round(score * 100, 2)
                })

    result = pd.DataFrame(duplicates)

    if not result.empty:
        result = result.sort_values(
            by="Similarity",
            ascending=False
        ).reset_index(drop=True)

    return result
