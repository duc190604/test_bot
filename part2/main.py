import io
import os
from dotenv import load_dotenv
from openai import OpenAI

try:
    # Docker: PYTHONPATH=/app, chạy từ /app/part3
    from part2.loader import load_markdown_files
    from part2.chunker import chunk_text
except ModuleNotFoundError:
    # Local: chạy trực tiếp từ thư mục part2
    from loader import load_markdown_files
    from chunker import chunk_text

load_dotenv()

client = OpenAI()

VECTOR_STORE_ID = os.getenv("VECTOR_STORE_ID")


def get_or_create_vector_store():
    global VECTOR_STORE_ID

    if VECTOR_STORE_ID:
        print("Using existing Vector Store:", VECTOR_STORE_ID)
        return VECTOR_STORE_ID

    print("No VECTOR_STORE_ID found, creating new one...")
    vector_store = client.vector_stores.create(
        name="optisigns-help-center"
    )

    VECTOR_STORE_ID = vector_store.id
    print("Created Vector Store:", VECTOR_STORE_ID)
    print("Save this ID to .env for future runs")

    return VECTOR_STORE_ID


def main(docs_override=None):

    print("Start upload pipeline")

    vector_store_id = get_or_create_vector_store()

    docs = docs_override or load_markdown_files("../part1/output")
    print(f"Loaded {len(docs)} documents")

    files_uploaded = 0
    total_chunks = 0

    for doc in docs:
        print(f"\nProcessing doc: {doc['id']}")

        chunks = chunk_text(doc["text"])
        print(f"{len(chunks)} chunks")

        for i, chunk in enumerate(chunks):
            if not chunk.strip():
                continue

            total_chunks += 1
            print(f"Uploading chunk {i} ...", end="", flush=True)

            content = f"""ARTICLE_URL: {doc['url']}
ARTICLE_TITLE: {doc['title']}
SOURCE_ID: {doc['id']}
CHUNK_INDEX: {i}

{chunk}
"""
            try:
                file = client.files.create(
                    file=(
                        f"{doc['id']}_chunk_{i}.txt",
                        io.BytesIO(content.encode("utf-8"))
                    ),
                    purpose="assistants"
                )

                client.vector_stores.files.create(
                    vector_store_id=vector_store_id,
                    file_id=file.id
                )

                files_uploaded += 1

            except Exception as e:
                print("\nERROR:", e)
                return

    print("\nUpload completed")
    print(f"Loaded {len(docs)} documents")
    print(f"OpenAI Files uploaded : {files_uploaded}")
    print(f"Total chunks  : {total_chunks}")
    print(f"Vector Store  : {vector_store_id}")


if __name__ == "__main__":
    main()
