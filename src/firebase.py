import firebase_admin
from firebase_admin import credentials, firestore
import os

def initialize_firebase():
    if not firebase_admin._apps:
        # Use Application Default Credentials or explicit path if provided
        # For local dev, ensure GOOGLE_APPLICATION_CREDENTIALS is set
        # or use a service account key file if available
        try:
            cred = credentials.ApplicationDefault()
            firebase_admin.initialize_app(cred)
        except Exception as e:
            print(f"Error initializing Firebase: {e}")
            # Fallback or re-raise depending on requirements

def get_db():
    initialize_firebase()
    return firestore.client()
