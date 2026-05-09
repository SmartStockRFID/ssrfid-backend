from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship, Mapped, mapped_column

from app.models.base import Base
from app.models.mixins import TimestampMixin


class Peca(Base, TimestampMixin):
    __tablename__ = "pecas"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nome: Mapped[str] = mapped_column(nullable=False)
    codigo_produto: Mapped[str] = mapped_column(unique=True, nullable=False)
    descricao: Mapped[str] = mapped_column(nullable=False)
    localizacao: Mapped[str] = mapped_column(nullable=False)
    created_by: Mapped[int] = mapped_column(ForeignKey("usuarios.id"), nullable=False)
    usuario = relationship("Usuario", back_populates="pecas_criadas")
