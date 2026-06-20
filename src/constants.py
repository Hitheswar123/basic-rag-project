GITHUB_RAW_URL = "https://raw.githubusercontent.com/tnahddisttud/sample-doc/refs/heads/main/atliqai_hr_policies.txt"
CHUNK_SIZE = 50
GROQ_MODEL  = "openai/gpt-oss-safeguard-20b"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
COLLECTION_NAME = "hr_policies"
SYSTEM_PROMPT = """You are a helpful HR assistant.
Answer the user's question using ONLY the context provided below.
If the context does not contain enough information, say so — do not make things up.
Always cite the section name when referencing specific information."""