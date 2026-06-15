"""Create Post table

Revision ID: 4cb50768ec4a
Revises: 
Create Date: 2026-06-14 14:18:08.875553

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '4cb50768ec4a'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table("posts", sa.Column("id", sa.INTEGER(), nullable=False, primary_key=True),
                    sa.Column("title", sa.String(), nullable=False))
    


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_table("posts")
    
