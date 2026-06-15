"""add content column to the post table

Revision ID: d4f80af9dea1
Revises: 4cb50768ec4a
Create Date: 2026-06-14 14:35:59.877195

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'd4f80af9dea1'
down_revision: Union[str, Sequence[str], None] = '4cb50768ec4a'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.add_column("posts", sa.Column("content", sa.String(), nullable=False))
    


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_column("posts", "content")
    
