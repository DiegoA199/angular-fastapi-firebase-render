import json

import firebase_admin
from firebase_admin import credentials, firestore

from app.core.config import settings

firebase_app = None


def initialize_firebase():
    """Inicializa Firebase Admin SDK usando JSON desde variable de entorno."""
    global firebase_app

    if firebase_admin._apps:
        firebase_app = firebase_admin.get_app()
        return firebase_app

    credentials_dict = json.loads(settings.firebase_credentials_json)
    cred = credentials.Certificate(credentials_dict)
    firebase_app = firebase_admin.initialize_app(cred)
    return firebase_app


def get_firestore_client():
    initialize_firebase()
    return firestore.client()
