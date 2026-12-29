"""new db

Revision ID: c095e1facac7
Revises: b6e8b7b1129e
Create Date: 2026-12-29 16:31:11.149728

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'c095e1facac7'
down_revision: Union[str, Sequence[str], None] = 'b6e8b7b1129e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    pass


def downgrade() -> None:
    """Downgrade schema."""
    pass
