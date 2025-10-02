"""add foreign-key to posts table

Revision ID: 626f1098adc2
Revises: bb30bb4efe73
Create Date: 2025-09-30 21:26:06.260189

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '626f1098adc2'
down_revision: Union[str, Sequence[str], None] = 'bb30bb4efe73'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    # Add a new column 'owner_id' to the 'posts' table
    op.add_column('posts', sa.Column('owner_id', sa.Integer(), nullable=False))
    
    # Create a foreign key constraint linking posts.owner_id to users.id
    op.create_foreign_key(
        'post_users_fk',              # Name of the foreign key constraint
        source_table='posts',          # Table that contains the foreign key
        referent_table='postusers',        # Table being referenced
        local_cols=['owner_id'],       # Column in 'posts' table
        remote_cols=['id'],            # Column in 'users' table being referenced
        ondelete="CASCADE"             # If user is deleted, delete their posts too
    )
    pass


def downgrade():
    # Remove the foreign key constraint first (must remove constraint before dropping column)
    op.drop_constraint('post_users_fk', table_name='posts')
    
    # Remove the 'owner_id' column from 'posts' table
    op.drop_column('posts', 'owner_id')
    pass