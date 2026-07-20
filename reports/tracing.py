import os
from dotenv import load_dotenv
from langfuse import get_client

load_dotenv()

langfuse = get_client()


def verify_connection() -> bool:
    """Call once at startup to confirm keys are valid and the network path works."""
    ok = langfuse.auth_check()
    if ok:
        print("[Langfuse] Connected successfully.")
    else:
        print("[Langfuse] Connection FAILED — check .env keys and LANGFUSE_BASE_URL.")
    return ok