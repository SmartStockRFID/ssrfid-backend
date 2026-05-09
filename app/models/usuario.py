from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship, Mapped, mapped_column

from app.models.base import Base
from app.models.mixins import TimestampMixin
from app.schemas.usuario import RoleEnum


class Usuario(Base, TimestampMixin):
    __tablename__ = "usuarios"
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    username: Mapped[str] = mapped_column(unique=True, nullable=False)
    is_active: Mapped[bool] = mapped_column(default=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(nullable=False)
    role: Mapped[RoleEnum] = mapped_column(nullable=False)
    created_by_id: Mapped[int | None] = mapped_column(ForeignKey("usuarios.id"))
    created_by: Mapped["Usuario | None"] = relationship(
        "Usuario", remote_side=[id], backref="created_users", foreign_keys=[created_by_id]
    )
    pecas_criadas = relationship("Peca", back_populates="usuario")
