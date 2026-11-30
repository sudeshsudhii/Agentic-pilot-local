from __future__ import annotations

import hashlib
import re

import pytest
from chromadb.api.types import EmbeddingFunction


class HashEmbeddingFunction(EmbeddingFunction[list[str]]):
    """Small deterministic lexical embedder for isolated Chroma tests."""

    def __init__(self) -> None:
        pass

    def __call__(self, input: list[str]) -> list[list[float]]:
        vectors = []
        for document in input:
            vector = [0.0] * 512
            for token in re.findall(r"\w+", document.lower()):
                index = int.from_bytes(hashlib.sha256(token.encode()).digest()[:2], "big") % len(vector)
                vector[index] = 1.0
            vectors.append(vector)
        return vectors

    @staticmethod
    def name() -> str:
        return "test-hash-embedding"

    def get_config(self) -> dict[str, object]:
        return {}

    @staticmethod
    def build_from_config(config: dict[str, object]) -> HashEmbeddingFunction:
        return HashEmbeddingFunction()


@pytest.fixture
def local_embedding_function() -> HashEmbeddingFunction:
    return HashEmbeddingFunction()
