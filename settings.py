
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get Gemini API key securely
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Validate API key
if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Please check your .env file."
    )
