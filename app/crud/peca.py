from sqlalchemy.orm import Session

from app.models.peca import Peca
from app.models.usuario import Usuario
from app.schemas.peca import PecaCreate, PecaFilter, PecaUpdate


def create_peca(db: Session, peca: PecaCreate, created_by: Usuario):
    db_peca = Peca(**peca.model_dump())
    db_peca.created_by = created_by.id
    db.add(db_peca)
    db.commit()
    db.refresh(db_peca)
    return db_peca


def get_peca_por_id(db: Session, peca_id: int):
    return db.query(Peca).filter(Peca.id == peca_id).first()


def update_peca(db: Session, peca_id: int, peca: PecaUpdate):
    db_peca = db.query(Peca).filter(Peca.id == peca_id).first()
    if db_peca:
        for key, value in peca.model_dump(exclude_unset=True).items():
            setattr(db_peca, key, value)
        db.commit()
        db.refresh(db_peca)
    return db_peca


def get_todas_pecas(db: Session, filtros: PecaFilter) -> list[Peca]:
    query = db.query(Peca)

    if filtros.nome:
        query = query.filter(Peca.nome.ilike(f"%{filtros.nome}%"))

    if filtros.codigo_categoria:
        query = query.filter(Peca.codigo_categoria == filtros.codigo_categoria)

    return query.all()


def delete_peca(db: Session, peca_id: int):
    db_peca = db.query(Peca).filter(Peca.id == peca_id).first()
    if db_peca:
        db.delete(db_peca)
        db.commit()
    return db_peca
