import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    TRELLO_API_KEY = os.getenv("TRELLO_API_KEY")
    TRELLO_TOKEN = os.getenv("TRELLO_TOKEN")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

    @classmethod
    def validate(cls):
        if not cls.TRELLO_API_KEY or not cls.TRELLO_TOKEN:
            raise ValueError("Missing Trello credentials. Please set TRELLO_API_KEY and TRELLO_TOKEN in .env file.")
