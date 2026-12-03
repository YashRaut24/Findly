import os # helps in interacting in operating system
from dotenv import load_dotenv # loads variables from .env file

load_dotenv() # reads the .env file

GROQ_API_KEY = os.getenv("GROQ_API_KEY") # stores the groq api key from .env to variable
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY") # optional YouTube Data API key
EMBEDDING_MODEL = "all-MiniLM-L6-v2" # model which will convert text into vectors(embeddings)
LLM_MODEL = "llama-3.1-8b-instant" # specifies llm for generating answers
CHROMA_PATH = os.getenv("CHROMA_PATH", "./chroma_findly") # path where chroma vector db will be stored
COLLECTION_NAME = "findly_kb" # name of collection (like table in db)
TOP_K_RESULTS = 5 # retrieve 5 most relevant document chunks from vector db
CHUNK_SIZE = 300 # split documents into 300 characters/tokens
CHUNK_OVERLAP = 30 # each chunk overlaps the previous one by 30 chunks as it helps in understanding the context of a line

ALLOWED_ORIGINS = [
    origin.strip()
    for origin in os.getenv("ALLOWED_ORIGINS", "http://localhost:5173").split(",")
    if origin.strip()
]
MAX_UPLOAD_BYTES = int(os.getenv("MAX_UPLOAD_BYTES", str(5 * 1024 * 1024)))

DEMO_CLEARED_FLAG = os.getenv("DEMO_CLEARED_FLAG", "./demo_cleared.flag")

def is_demo_cleared() -> bool:
    return os.path.exists(DEMO_CLEARED_FLAG)

def mark_demo_cleared():
    flag_dir = os.path.dirname(os.path.abspath(DEMO_CLEARED_FLAG))
    if flag_dir:
        os.makedirs(flag_dir, exist_ok=True)
    with open(DEMO_CLEARED_FLAG, "w") as f:
        f.write("true")
