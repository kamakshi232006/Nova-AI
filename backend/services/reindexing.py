"""Safe rebuilding of a FAISS index after changing embedding models."""

import os
import shutil
import tempfile
from typing import Optional

from config.settings import settings
from models.search import IndexRebuildResponse
from services.chunker import TextChunker
from services.document_store import get_stored_document
from services.embedding import BaseEmbeddingProvider, GeminiEmbeddingProvider
from services.vector_store import FAISSVectorStore


def rebuild_vector_index(
    embedding_provider: Optional[BaseEmbeddingProvider] = None,
) -> IndexRebuildResponse:
    """Re-embed exactly the documents present in the current FAISS index."""
    directory = os.path.abspath(settings.VECTOR_STORE_DIR)
    parent_directory = os.path.dirname(directory)
    os.makedirs(parent_directory, exist_ok=True)

    current_store = FAISSVectorStore(directory=directory)
    if (
        current_store.index is None
        or not current_store.metadata_store
        or current_store.index.ntotal != len(current_store.metadata_store)
    ):
        raise ValueError(
            "The existing FAISS index is empty or inconsistent; "
            "it was not changed."
        )

    document_ids = list(
        dict.fromkeys(
            metadata.get("document_id")
            for metadata in current_store.metadata_store
            if metadata.get("document_id")
        )
    )
    if not document_ids:
        raise ValueError(
            "The existing FAISS index does not identify any documents; "
            "it was not changed."
        )

    provider = embedding_provider or GeminiEmbeddingProvider()
    chunker = TextChunker()
    staging_directory = tempfile.mkdtemp(
        prefix=f".{os.path.basename(directory)}.rebuild-",
        dir=parent_directory,
    )
    backup_directory = None

    try:
        rebuilt_store = FAISSVectorStore(directory=staging_directory)
        chunks_created = 0
        for document_id in document_ids:
            document = get_stored_document(document_id)
            if document is None:
                raise ValueError(
                    f"Indexed document '{document_id}' is missing from "
                    "document storage; the existing index was not changed."
                )

            chunks = chunker.chunk_document(document)
            if not chunks:
                raise ValueError(
                    f"Indexed document '{document_id}' has no extractable "
                    "text; the existing index was not changed."
                )

            embeddings = provider.embed_documents(
                [chunk.text for chunk in chunks]
            )
            rebuilt_store.add_chunks(chunks, embeddings)
            chunks_created += len(chunks)

        if rebuilt_store.index is None or rebuilt_store.dimension is None:
            raise RuntimeError("Rebuilding the FAISS index produced no vectors.")
        rebuilt_store.save_local()

        backup_directory = tempfile.mkdtemp(
            prefix=f".{os.path.basename(directory)}.backup-",
            dir=parent_directory,
        )
        os.rmdir(backup_directory)

        original_moved = False
        if os.path.exists(directory):
            os.replace(directory, backup_directory)
            original_moved = True
        try:
            os.replace(staging_directory, directory)
        except OSError:
            if original_moved:
                os.replace(backup_directory, directory)
                backup_directory = None
            raise

        if backup_directory is not None:
            shutil.rmtree(backup_directory)
            backup_directory = None

        return IndexRebuildResponse(
            documents_reindexed=len(document_ids),
            chunks_created=chunks_created,
            dimension=rebuilt_store.dimension,
        )
    finally:
        if os.path.exists(staging_directory):
            shutil.rmtree(staging_directory)
