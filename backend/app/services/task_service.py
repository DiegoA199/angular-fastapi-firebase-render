from datetime import datetime, timezone
from uuid import uuid4

from app.core.firebase import get_firestore_client
from app.models.task import TaskCreate, TaskUpdate

COLLECTION_NAME = "tasks"


class TaskService:
    def __init__(self):
        self.firestore = get_firestore_client()

    def list_tasks(self) -> list[dict]:
        docs = self.firestore.collection(COLLECTION_NAME).order_by("created_at").stream()
        return [self._serialize_for_api({"id": doc.id, **doc.to_dict()}) for doc in docs]

    def create_task(self, payload: TaskCreate) -> dict:
        task_id = str(uuid4())
        now = datetime.now(timezone.utc)
        data = {
            "title": payload.title,
            "description": payload.description,
            "completed": payload.completed,
            "created_at": now,
            "updated_at": now,
        }

        self.firestore.collection(COLLECTION_NAME).document(task_id).set(data)
        return self._serialize_for_api({"id": task_id, **data})

    def get_task(self, task_id: str) -> dict | None:
        doc = self.firestore.collection(COLLECTION_NAME).document(task_id).get()
        if not doc.exists:
            return None
        return self._serialize_for_api({"id": doc.id, **doc.to_dict()})

    def update_task(self, task_id: str, payload: TaskUpdate) -> dict | None:
        current = self.get_task(task_id)
        if not current:
            return None

        update_data = payload.model_dump(exclude_unset=True)
        update_data["updated_at"] = datetime.now(timezone.utc)

        ref = self.firestore.collection(COLLECTION_NAME).document(task_id)
        ref.update(update_data)

        return self.get_task(task_id)

    def delete_task(self, task_id: str) -> bool:
        current = self.get_task(task_id)
        if not current:
            return False

        self.firestore.collection(COLLECTION_NAME).document(task_id).delete()
        return True

    @staticmethod
    def _serialize_for_api(data: dict) -> dict:
        serialized = {}
        for key, value in data.items():
            if isinstance(value, datetime):
                serialized[key] = value.isoformat()
            else:
                serialized[key] = value
        return serialized
