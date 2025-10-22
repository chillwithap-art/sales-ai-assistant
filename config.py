import os
from dotenv import load_dotenv
load_dotenv()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class BaseConfig:
    SECRET_KEY = os.environ.get("SECRET_KEY", "dev-secret-key")
    OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
    MEMORY_JSON_PATH = os.environ.get("MEMORY_JSON_PATH", os.path.join(BASE_DIR, "conversation_memory.json"))
    SQLITE_URL = os.environ.get("SQLITE_URL", f"sqlite:///{os.path.join(BASE_DIR, 'memory.db')}")
    DEFAULT_MODEL = os.environ.get("DEFAULT_MODEL", "gpt-4o-mini")
    MAX_MEMORY_MESSAGES = int(os.environ.get("MAX_MEMORY_MESSAGES", "50"))

class DevelopmentConfig(BaseConfig):
    DEBUG = True

class ProductionConfig(BaseConfig):
    DEBUG = False
