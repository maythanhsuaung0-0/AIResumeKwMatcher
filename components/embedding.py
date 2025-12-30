import os
import numpy as np
from numpy.linalg import norm
from google.genai.types import EmbedContentConfig

EMBEDDING_MODEL = "models/gemini-embedding-001"


def get_embedding(text, client):
    config = EmbedContentConfig(task_type="SEMANTIC_SIMILARITY")
    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=[text],
        config=config)
    return response.embeddings[0].values


def find_similarity(rsm_text, jd_text, client):
    rsm_vector = get_embedding(rsm_text, client)
    jd_vector = get_embedding(jd_text, client)
    # find consine similarity by using
    # dot product(to find alignment, and magnitude)
    # divided by norm (to scale down them to 1)
    cosine_similarity = np.dot(rsm_vector, jd_vector) / \
        (norm(rsm_vector) * norm(jd_vector))
    match_percentage = cosine_similarity * 100
    return match_percentage
