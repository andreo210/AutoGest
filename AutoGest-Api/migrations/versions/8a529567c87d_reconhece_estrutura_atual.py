"""Reconhece estrutura atual

Revision ID: 8a529567c87d
Revises: 703ec41b238b
Create Date: 2025-10-25 14:54:06.545523

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

# revision identifiers, used by Alembic.
revision: str = '8a529567c87d'
down_revision: Union[str, Sequence[str], None] = '703ec41b238b'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    pass
    # ### end Alembic commands ###


def downgrade():
    pass
    # ### end Alembic commands ###