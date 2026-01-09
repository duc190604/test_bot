import tiktoken

MAX_TOKENS = 500
enc = tiktoken.get_encoding("cl100k_base")

def chunk_text(text: str):
    lines = text.split("\n")
    chunks = []
    cur = ""

    for line in lines:
        if len(enc.encode(cur + line)) > MAX_TOKENS:
            chunks.append(cur.strip())
            cur = line
        else:
            cur += "\n" + line

    if cur.strip():
        chunks.append(cur.strip())

    return chunks
