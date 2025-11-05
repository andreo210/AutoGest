"""Verificando

Revision ID: 160e8f71d043
Revises: 51a45133b31e
Create Date: 2025-10-25 15:24:48.633413

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

# revision identifiers, used by Alembic.
revision: str = '160e8f71d043'
down_revision: Union[str, Sequence[str], None] = '51a45133b31e'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    pass
    # ### end Alembic commands ###


def downgrade():
    pass
    # ### end Alembic commands ###