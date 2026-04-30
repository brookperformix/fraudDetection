"""Add pgvector extension and embedding column on document_chunks.

Revision ID: 20260430_02
Revises: 20260427_01
Create Date: 2026-04-30
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from pgvector.sqlalchemy import Vector

revision: str = "20260430_02"
down_revision: Union[str, Sequence[str], None] = "20260427_01"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None

# Must match app.core.config Settings.openai_embedding_dimensions (default 1536).
_EMBEDDING_DIM = 1536


def upgrade() -> None:
    op.execute(sa.text("CREATE EXTENSION IF NOT EXISTS vector"))
    op.add_column(
        "document_chunks",
        sa.Column("embedding", Vector(_EMBEDDING_DIM), nullable=True),
    )
    op.execute(
        sa.text(
            """
            CREATE INDEX IF NOT EXISTS ix_document_chunks_embedding_hnsw
            ON document_chunks
            USING hnsw (embedding vector_cosine_ops)
            """
        )
    )


def downgrade() -> None:
    op.execute(sa.text("DROP INDEX IF EXISTS ix_document_chunks_embedding_hnsw"))
    op.drop_column("document_chunks", "embedding")
    # Leave the vector extension installed; other DBs may rely on it.
