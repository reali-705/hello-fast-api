"""Módulo de rotas para operações relacionadas a Tarefas."""

from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select

from hello_fast_api.database import get_db
from hello_fast_api.security import get_permissao_usuario
from hello_fast_api.models.usuario import Usuario as UsuarioModel
from hello_fast_api.models.enums import TarefaStatus
from hello_fast_api.models.tarefa import Tarefa as TarefaModel
from hello_fast_api.schemas.tarefa import TarefaCreate, TarefaPublic, TarefaUpdate


router = APIRouter(prefix="/tasks", tags=["Tasks"])


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=TarefaPublic)
def create_task(
    tarefa: TarefaCreate,
    db: Session = Depends(get_db),
    current_user: UsuarioModel = Depends(get_permissao_usuario),
) -> TarefaPublic:
    """Rota para criar uma nova tarefa associada ao usuário autenticado."""
    nova_tarefa = TarefaModel(
        titulo=tarefa.titulo,
        descricao=tarefa.descricao,
        status=tarefa.status,
        usuario_id=current_user.id,
    )

    db.add(nova_tarefa)
    db.commit()
    db.refresh(nova_tarefa)

    return nova_tarefa


@router.get("/", response_model=list[TarefaPublic])
def get_tasks(
    db: Session = Depends(get_db),
    current_user: UsuarioModel = Depends(get_permissao_usuario),
    offset: int = 0,
    limit: int = 5,
    status: TarefaStatus | None = None,  # pylint: disable=redefined-outer-name
) -> list[TarefaPublic]:
    """
    Rota para obter todas as tarefas do usuário autenticado.
    """
    filtro = select(TarefaModel).where(TarefaModel.usuario_id == current_user.id)

    if status:
        filtro = filtro.where(TarefaModel.status == status)

    filtro = filtro.offset(offset).limit(limit)

    return db.scalars(filtro).all()


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
    current_user: UsuarioModel = Depends(get_permissao_usuario),
) -> None:
    """Rota para deletar uma tarefa específica do usuário autenticado."""
    filtro = select(TarefaModel).where(
        TarefaModel.id == task_id, TarefaModel.usuario_id == current_user.id
    )
    tarefa = db.scalars(filtro).first()

    if not tarefa:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada.")

    db.delete(tarefa)
    db.commit()

    return None


@router.patch("/{task_id}", response_model=TarefaPublic)
def update_task(
    task_id: int,
    tarefa_atualizada: TarefaUpdate,
    db: Session = Depends(get_db),
    current_user: UsuarioModel = Depends(get_permissao_usuario),
) -> TarefaPublic:
    """Rota para atualizar uma tarefa específica do usuário autenticado."""
    filtro = select(TarefaModel).where(
        TarefaModel.id == task_id, TarefaModel.usuario_id == current_user.id
    )
    tarefa = db.scalars(filtro).first()

    if not tarefa:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada.")

    for chave, valor in tarefa_atualizada.model_dump(exclude_unset=True).items():
        setattr(tarefa, chave, valor)

    db.add(tarefa)
    db.commit()
    db.refresh(tarefa)

    return tarefa
