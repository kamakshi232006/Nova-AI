"""Tests for rebuilding a FAISS index after changing embedding dimensions."""

import pytest

from config.settings import settings
from models.chunk import TextChunk
from models.document import DocumentPage, IngestedDocument
from services.document_store import save_document
from services.embedding import BaseEmbeddingProvider
from services.reindexing import rebuild_vector_index
from services.vector_store import FAISSVectorStore


class ThreeDimensionalEmbeddingProvider(BaseEmbeddingProvider):
    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        return [[1.0, 0.0, 0.0] for _ in texts]

    def embed_query(self, text: str) -> list[float]:
        return [1.0, 0.0, 0.0]


class FailingEmbeddingProvider(BaseEmbeddingProvider):
    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        raise RuntimeError("Embedding request failed.")

    def embed_query(self, text: str) -> list[float]:
        raise RuntimeError("Embedding request failed.")


def create_document(document_id: str) -> IngestedDocument:
    return IngestedDocument(
        document_id=document_id,
        filename=f"{document_id}.txt",
        file_type="txt",
        mime_type="text/plain",
        file_size=20,
        character_count=20,
        pages=[DocumentPage(page_number=1, text="Existing indexed content.")],
        is_indexed=True,
    )


def create_legacy_index(directory: str, document: IngestedDocument) -> None:
    store = FAISSVectorStore(directory=directory)
    chunk = TextChunk(
        chunk_id=f"{document.document_id}_p1_c0",
        document_id=document.document_id,
        user_id=document.user_id,
        page_number=1,
        chunk_index=0,
        text="Existing indexed content.",
        character_count=26,
    )
    store.add_chunks([chunk], [[1.0, 0.0]])
    store.add_chunks([chunk], [[1.0, 0.0]])
    store.save_local()


def test_rebuild_reembeds_only_documents_in_the_existing_index(
    tmp_path, monkeypatch
):
    documents_dir = tmp_path / "documents"
    vector_dir = tmp_path / "vectors"
    monkeypatch.setattr(settings, "DOCUMENTS_DIR", str(documents_dir))
    monkeypatch.setattr(settings, "VECTOR_STORE_DIR", str(vector_dir))

    indexed_document = create_document("indexed-document")
    unindexed_document = create_document("unindexed-document")
    unindexed_document.is_indexed = False
    save_document(indexed_document)
    save_document(unindexed_document)
    create_legacy_index(str(vector_dir), indexed_document)

    result = rebuild_vector_index(ThreeDimensionalEmbeddingProvider())
    rebuilt = FAISSVectorStore(directory=str(vector_dir))

    assert result.documents_reindexed == 1
    assert result.chunks_created == 1
    assert result.dimension == 3
    assert rebuilt.index is not None
    assert rebuilt.index.ntotal == 1
    assert rebuilt.dimension == 3
    assert rebuilt.metadata_store[0]["document_id"] == "indexed-document"
    assert not list(tmp_path.glob(".vectors.rebuild-*"))


def test_failed_rebuild_keeps_the_existing_index(tmp_path, monkeypatch):
    documents_dir = tmp_path / "documents"
    vector_dir = tmp_path / "vectors"
    monkeypatch.setattr(settings, "DOCUMENTS_DIR", str(documents_dir))
    monkeypatch.setattr(settings, "VECTOR_STORE_DIR", str(vector_dir))

    document = create_document("indexed-document")
    save_document(document)
    create_legacy_index(str(vector_dir), document)

    with pytest.raises(RuntimeError, match="Embedding request failed"):
        rebuild_vector_index(FailingEmbeddingProvider())

    original = FAISSVectorStore(directory=str(vector_dir))
    assert original.dimension == 2
    assert original.index is not None
    assert original.index.ntotal == 2
    assert not list(tmp_path.glob(".vectors.rebuild-*"))
