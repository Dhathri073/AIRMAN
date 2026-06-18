"""initial migration

Revision ID: 0001_initial
Revises: 
Create Date: 2026-06-18
"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '0001_initial'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    # Use SQLModel metadata to create all tables
    from app.db.models import SQLModel
    from app.db.database import engine
    SQLModel.metadata.create_all(engine)


def downgrade():
    from app.db.models import SQLModel
    from app.db.database import engine
    SQLModel.metadata.drop_all(engine)
