"""Modelo Verbatim."""

from __future__ import annotations

from datetime import datetime
from typing import TYPE_CHECKING, Optional

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    Float,
    ForeignKey,
    Index,
    Integer,
    String,
    Text,
    UniqueConstraint,
    text,
)
from sqlalchemy import event
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.models.base import Base

if TYPE_CHECKING:
    from src.models.empresa import Empresa
    from src.models.fonte import Fonte
    from src.models.local import Local
    from src.models.usuario import Usuario


class Verbatim(Base):
    __tablename__ = "verbatins"
    __table_args__ = (
        UniqueConstraint("empresa_id", "hash_dedup"),
        # Índice parcial UNIQUE (espelha migration 015): dedup autoritativo por
        # review_id_externo quando não-nulo. Postgres e SQLite suportam partial.
        Index(
            "idx_verbatins_review_ext",
            "fonte_id",
            "review_id_externo",
            unique=True,
            sqlite_where=text("review_id_externo IS NOT NULL"),
            postgresql_where=text("review_id_externo IS NOT NULL"),
        ),
        # CHECKs estáveis (espelham migration 006). NULL passa (coluna nullable).
        CheckConstraint(
            "subpilar IN ('P1','P2','P3','D1','D2','D3','Pa1','Pa2','Pa3',"
            "'A1','A2','A3','sem_lastro')",
            name="ck_verbatins_subpilar",
        ),
        CheckConstraint(
            "tipo IN ('promotor','conversivel','detrator','inativo')",
            name="ck_verbatins_tipo",
        ),
        # índices de performance (espelham as migrations)
        Index("idx_verbatins_empresa", "empresa_id"),
        Index("idx_verbatins_fonte", "fonte_id"),
        Index("idx_verbatins_local", "local_id"),
        Index("idx_verbatins_data", "data_criacao_original"),
        Index("idx_verbatins_classif", "subpilar", "tipo"),
        Index("idx_verbatins_pessoa", "pessoa_id"),
        Index("idx_verbatins_caso", "caso_id"),
        Index("idx_verbatins_respondente", "respondente_id"),
        Index("idx_verbatins_pergunta", "pergunta_id"),
        Index("idx_verbatins_lote", "import_lote_id"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    empresa_id: Mapped[int] = mapped_column(
        ForeignKey("empresas.id", ondelete="CASCADE"), nullable=False
    )
    local_id: Mapped[Optional[int]] = mapped_column(ForeignKey("locais.id", ondelete="SET NULL"))
    fonte_id: Mapped[int] = mapped_column(
        ForeignKey("fontes.id", ondelete="CASCADE"), nullable=False
    )
    # Eixo individual (frente Pessoa): ADITIVO, nasce NULL em todo verbatim
    # existente. Coexiste com `autor` (que PERMANECE — load-bearing no dedup do
    # pipeline); pessoa_id NUNCA substitui autor. SET NULL: apagar a Pessoa não
    # apaga o verbatim.
    pessoa_id: Mapped[Optional[int]] = mapped_column(ForeignKey("pessoa.id", ondelete="SET NULL"))
    # Caso (frente ReclameAqui): ADITIVO, nasce NULL. A `description` inicial de
    # uma reclamação RA aponta pro seu Caso — é o ÚNICO verbatim de valência por
    # caso (respostas/réplicas vivem em Caso.thread_json, não viram verbatim).
    # SET NULL: apagar o Caso não apaga o verbatim. Ver src/models/caso.py.
    caso_id: Mapped[Optional[int]] = mapped_column(ForeignKey("casos.id", ondelete="SET NULL"))
    # Eixo pesquisa (frente Coleta estruturada): ADITIVO, nasce NULL. Só o verbatim
    # nascido de resposta de pesquisa (coleta-proposito, src/pesquisa/coleta.py) aponta
    # pro seu Respondente — review espontâneo (RA/Google/Excel) fica NULL. Fecha a
    # corrente verbatim → respondente → pesquisa (e liga o anônimo, pessoa_id NULL, ao
    # respondente). SET NULL: apagar o Respondente não apaga o verbatim.
    respondente_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("respondente.id", ondelete="SET NULL")
    )
    # Pergunta respondida (frente Coleta estruturada): ADITIVO, nasce NULL. Só o
    # verbatim de resposta de pesquisa (coleta-proposito) aponta pra pergunta — review
    # espontâneo fica NULL. É o elo que a tela de respostas usa pra agregar POR PERGUNTA
    # (retorno_pesquisa em modo coleta). SET NULL: apagar a pergunta não apaga o verbatim.
    pergunta_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("pesquisa_perguntas.id", ondelete="SET NULL")
    )
    # Onda 2: lote de import que CRIOU este verbatim (NULL = coleta/scraping/pré-Onda 2).
    # Desfazer o lote apaga por este predicado indexado; CASCADE leva embeddings/temas/
    # reclassificações, e a pós-coleta recompõe os agregados.
    import_lote_id: Mapped[Optional[int]] = mapped_column(
        ForeignKey("importacao_lotes.id", ondelete="SET NULL")
    )
    texto: Mapped[str] = mapped_column(Text, nullable=False)
    autor: Mapped[Optional[str]] = mapped_column(String)
    data_criacao_original: Mapped[Optional[datetime]] = mapped_column(DateTime)
    data_coleta: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    hash_dedup: Mapped[Optional[str]] = mapped_column(String)

    subpilar: Mapped[Optional[str]] = mapped_column(String)
    tipo: Mapped[Optional[str]] = mapped_column(String)
    confianca: Mapped[Optional[float]] = mapped_column(Float)
    justificativa: Mapped[Optional[str]] = mapped_column(Text)
    prompt_versao: Mapped[Optional[str]] = mapped_column(String, default="v3.0")

    # Frente Jornada: etapa DOMINANTE da jornada (por-empresa). Gravada CRUA + a
    # confiança própria da etapa; o limiar do knob (baixa confiança em texto curto
    # genérico → 'nenhuma') é aplicado na LEITURA, não aqui — assim é re-tunável sem
    # re-classificar. NULL = empresa sem jornada OU verbatim não classificado p/ etapa.
    # 'nenhuma' é valor VÁLIDO (verbatim que não fala de etapa). Sem CheckConstraint:
    # a lista é por-empresa (ver EmpresaJornadaEtapa). ``etapa_versao`` versiona lazy
    # (espelha prompt_versao): o verbatim mantém a etapa da versão sob a qual foi lido.
    etapa: Mapped[Optional[str]] = mapped_column(String)
    etapa_confianca: Mapped[Optional[float]] = mapped_column(Float)
    etapa_versao: Mapped[Optional[int]] = mapped_column(Integer)

    # CP-D3: reviews ratings-only + dedup robusto.
    tem_texto: Mapped[bool] = mapped_column(Boolean, default=True)
    rating: Mapped[Optional[int]] = mapped_column(Integer)
    review_id_externo: Mapped[Optional[str]] = mapped_column(String)

    reclassificado_em: Mapped[Optional[datetime]] = mapped_column(DateTime)
    reclassificado_por: Mapped[Optional[int]] = mapped_column(
        ForeignKey("usuarios.id", ondelete="SET NULL")
    )
    subpilar_anterior: Mapped[Optional[str]] = mapped_column(String)
    # Catálogo de rupturas: destino do encaixe — código da linha, "sem_assunto" ou "nao_cabe".
    # NULL = ainda não encaixado (o encaixe só processa NULL). Quem muda subpilar/tipo zera.
    catalogo_destino: Mapped[Optional[str]] = mapped_column(String)
    tipo_anterior: Mapped[Optional[str]] = mapped_column(String)
    local_anterior: Mapped[Optional[int]] = mapped_column(Integer)

    empresa: Mapped["Empresa"] = relationship("Empresa")
    local: Mapped[Optional["Local"]] = relationship("Local", foreign_keys=[local_id])
    fonte: Mapped["Fonte"] = relationship("Fonte")
    reclassificador: Mapped[Optional["Usuario"]] = relationship(
        "Usuario", foreign_keys=[reclassificado_por]
    )

    def __repr__(self) -> str:
        return f"<Verbatim id={self.id} subpilar={self.subpilar}>"


def _zerar_encaixe_se_mudou(target, valor, antigo, _initiator):
    # Catálogo de rupturas: o encaixe escolheu a linha entre as da posição e do lado que o
    # comentário TINHA. Mudou subpilar ou tipo (classificador, reclassificação manual ou por
    # versão de prompt), o destino zera e o encaixe refaz — e troca o vínculo antigo.
    if antigo is not valor and antigo != valor:
        target.catalogo_destino = None


event.listen(Verbatim.subpilar, "set", _zerar_encaixe_se_mudou)
event.listen(Verbatim.tipo, "set", _zerar_encaixe_se_mudou)
