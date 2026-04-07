import enum

from sqlalchemy import Column, DateTime, ForeignKey, Integer, String, UniqueConstraint, func
from sqlalchemy.orm import relationship, Mapped, mapped_column

from app.models.base import Base
from app.models.mixins import TimestampMixin
from app.models.peca import Peca  # noqa
from app.models.usuario import Usuario  # noqa
import datetime


class StatusConferencia(str, enum.Enum):
    INICIADA = "iniciada"
    FINALIZADA = "finalizada"
    CANCELADA = "cancelada"


# Tabela somente para consultas otimizadas de unicidade
class TagLida(Base):
    __tablename__ = "tag_lida"
    id = Column(Integer, primary_key=True, index=True)
    conferencia_id = Column(Integer, ForeignKey("conferencia.id"), nullable=False)
    rfid_uuid = Column(String, nullable=False, unique=True)


class Leitura(Base):
    __tablename__ = "leitura"
    id = Column(Integer, primary_key=True, index=True)
    produto_id = Column(Integer, ForeignKey("pecas.id"), nullable=False)
    conferencia_id = Column(Integer, ForeignKey("conferencia.id"), nullable=False)
    codigo_categoria = Column(String, nullable=False)
    quantidade = Column(Integer, default=0)
    ultima_leitura_em = Column(DateTime(timezone=True), server_default=func.now())

    produto = relationship("Peca")
    conferencia = relationship("Conferencia", back_populates="leituras")

    __table_args__ = (
        UniqueConstraint(
            "conferencia_id", "produto_id", name="uq_conferencia_produto"
        ),  # Garante que não exista o mesmo produto associado a mesma conferência, isso é controlado pela quantidade
    )


class Evento(Base):
    __tablename__ = "evento"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    tipo_evento: Mapped[str] = mapped_column(nullable=False)
    descricao: Mapped[str] = mapped_column(nullable=False)
    ocorreu_em: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    conferencia_id: Mapped[int] = mapped_column(ForeignKey("conferencia.id"))

    conferencia: Mapped["Conferencia"] = relationship("Conferencia")


class Conferencia(TimestampMixin, Base):
    __tablename__ = "conferencia"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    id_funcionario: Mapped[int] = mapped_column(ForeignKey("usuarios.id"))
    iniciada_em: Mapped[datetime.datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    finalizada_em: Mapped[datetime.datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
    status: Mapped[StatusConferencia] = mapped_column(nullable=False, default=StatusConferencia.INICIADA)

    funcionario: Mapped["Usuario"] = relationship("Usuario")
    leituras = relationship("Leitura", back_populates="conferencia")
    eventos = relationship("Evento", back_populates="conferencia")
