from fastapi import APIRouter, HTTPException, status

from app.models.task import TaskCreate, TaskResponse, TaskUpdate
from app.services.task_service import TaskService

router = APIRouter()


def get_service() -> TaskService:
    return TaskService()


@router.get("/tasks", response_model=list[TaskResponse])
def list_tasks():
    return get_service().list_tasks()


@router.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate):
    return get_service().create_task(payload)


@router.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: str):
    task = get_service().get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: str, payload: TaskUpdate):
    task = get_service().update_task(task_id, payload)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: str):
    deleted = get_service().delete_task(task_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Task not found")
    return None
