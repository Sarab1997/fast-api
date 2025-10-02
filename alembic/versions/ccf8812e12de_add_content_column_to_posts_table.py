"""add content column to posts table

Revision ID: ccf8812e12de
Revises: 96171dd78f1d
Create Date: 2025-09-30 20:50:32.074111

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ccf8812e12de'
down_revision: Union[str, Sequence[str], None] = '96171dd78f1d'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column('posts', sa.Column('content',sa.String(),nullable=False))
    pass


def downgrade() -> None:
    op.drop_column('posts','content')
    pass
