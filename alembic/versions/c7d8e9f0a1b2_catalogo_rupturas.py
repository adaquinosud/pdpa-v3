"""catálogo de rupturas: colunas para tema-linha, chave por empresa e destino do encaixe (28/11).

ADITIVA: colunas novas, todas anuláveis ou com default, e um valor a mais aceito na origem do
vínculo de tema ('catalogo'; os que existem continuam valendo). A chave
``empresas.temas_catalogo`` nasce False em todas: o encaixe fica desligado até a virada.

Revision ID: c7d8e9f0a1b2
Revises: a9c1e3f5b7d2
"""

from typing import Sequence, Union

import sqlalchemy as sa
from alembic import op

revision: str = "c7d8e9f0a1b2"
down_revision: Union[str, None] = "a9c1e3f5b7d2"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column("temas", sa.Column("codigo", sa.String(), nullable=True))
    op.add_column("temas", sa.Column("subpilar", sa.String(), nullable=True))
    op.add_column("temas", sa.Column("lado", sa.String(), nullable=True))
    op.add_column("temas", sa.Column("generica", sa.Boolean(), nullable=True))
    op.add_column(
        "empresas",
        sa.Column("temas_catalogo", sa.Boolean(), nullable=False, server_default=sa.false()),
    )
    op.add_column("verbatins", sa.Column("catalogo_destino", sa.String(), nullable=True))
    op.drop_constraint("ck_verbatim_temas_origem", "verbatim_temas", type_="check")
    op.create_check_constraint(
        "ck_verbatim_temas_origem",
        "verbatim_temas",
        "origem IN ('llm','manual','merge','catalogo')",
    )


def downgrade() -> None:
    op.drop_constraint("ck_verbatim_temas_origem", "verbatim_temas", type_="check")
    op.create_check_constraint(
        "ck_verbatim_temas_origem", "verbatim_temas", "origem IN ('llm','manual','merge')"
    )
    op.drop_column("verbatins", "catalogo_destino")
    op.drop_column("empresas", "temas_catalogo")
    op.drop_column("temas", "generica")
    op.drop_column("temas", "lado")
    op.drop_column("temas", "subpilar")
    op.drop_column("temas", "codigo")
