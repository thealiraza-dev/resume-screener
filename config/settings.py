import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# App Mode Configuration
APP_MODE = os.getenv("APP_MODE", "development").lower() 

# Gemini Configuration
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Mocking Configuration
USE_MOCK_DATA = (APP_MODE == "development")

# Safety fallback: If GEMINI_API_KEY is missing or empty, force USE_MOCK_DATA = True
if not GEMINI_API_KEY:
    USE_MOCK_DATA = True
