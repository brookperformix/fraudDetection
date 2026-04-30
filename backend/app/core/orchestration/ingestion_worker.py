from __future__ import annotations

import io
import zipfile

from app.core.llm import get_openai_embedding_client
from app.core.orchestration.document_text_extraction import extract_plain_text_from_bytes
from app.core.text_chunking import split_text_into_chunks
from app.data.models import IngestionJob
from app.data.sources import (
    claim_next_queued_ingestion_job,
    create_document,
    download_bytes,
    get_session,
    insert_document_chunks,
    mark_ingestion_job_failed,
    mark_ingestion_job_succeeded,
    parse_s3_uri,
)


class IngestionWorkerOrchestration:
    """Processes queued ingestion jobs in a straight-through worker flow."""

    def process_next_job(self) -> bool:
        db = get_session()
        try:
            job = claim_next_queued_ingestion_job(db=db)
            if job is None:
                return False

            try:
                self._process_job(db=db, job=job)
                mark_ingestion_job_succeeded(db=db, job=job)
            except Exception:
                mark_ingestion_job_failed(db=db, job=job)
                raise
            return True
        finally:
            db.close()

    def _process_job(self, *, db, job: IngestionJob) -> None:
        if not job.source_uri:
            raise ValueError("Ingestion job source_uri is required.")

        embedding_client = get_openai_embedding_client()

        s3_ref = parse_s3_uri(job.source_uri)
        zip_bytes = download_bytes(bucket=s3_ref.bucket, key=s3_ref.key)

        with zipfile.ZipFile(io.BytesIO(zip_bytes)) as archive:
            for info in archive.infolist():
                if info.is_dir():
                    continue

                filename = info.filename.rsplit("/", maxsplit=1)[-1] or "uploaded-file"
                guessed_content_type = _guess_content_type(filename)
                source_uri = f"{job.source_uri}#{info.filename}"

                raw = archive.read(info)
                document = create_document(
                    db=db,
                    project_id=job.project_id,
                    ingestion_job_id=job.id,
                    title=filename,
                    source_uri=source_uri,
                    content_type=guessed_content_type,
                )

                plain = extract_plain_text_from_bytes(
                    filename=filename,
                    content_type=guessed_content_type,
                    data=raw,
                )
                if not plain:
                    continue

                chunk_texts = split_text_into_chunks(plain)
                if not chunk_texts:
                    continue

                vectors = embedding_client.embed_texts(chunk_texts)
                insert_document_chunks(
                    db=db,
                    document_id=document.id,
                    chunk_texts=chunk_texts,
                    embeddings=vectors,
                )

        db.commit()


def _guess_content_type(filename: str) -> str:
    suffix = filename.lower().rsplit(".", maxsplit=1)
    ext = suffix[1] if len(suffix) == 2 else ""
    if ext == "pdf":
        return "application/pdf"
    if ext in {"txt", "md"}:
        return "text/plain"
    if ext in {"jpg", "jpeg"}:
        return "image/jpeg"
    if ext == "png":
        return "image/png"
    return "application/octet-stream"
