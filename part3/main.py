import json
import os
from pathlib import Path

from hasher import file_hash
from part2.main import main as upload_pipeline
from part1.main import main as scrape_pipeline
from part2.loader import load_markdown_files

STATE_DIR = os.getenv("STATE_DIR", ".")
STATE_FILE = Path(STATE_DIR) / "state.json"
OUTPUT_DIR = "../part1/output"

def clear_output(folder):
    for f in Path(folder).glob("*.md"):
        f.unlink()

def load_state():
    if not STATE_FILE.exists():
        return {}

    content = STATE_FILE.read_text().strip()
    if not content:
        return {}

    return json.loads(content)



def save_state(state: dict):
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    
    STATE_FILE.write_text(
        json.dumps(state, indent=2),
        encoding="utf-8"
    )



def main():
    print("Daily OptiBot ingestion job")
    
    clear_output(OUTPUT_DIR)
    print("Running scraper...")
    scrape_pipeline(output_dir=OUTPUT_DIR)

    prev_state = load_state()

    added, updated, skipped = 0, 0, 0
    new_state = {}
    delta_docs = []

    docs = load_markdown_files(OUTPUT_DIR)
    print(f"Loaded {len(docs)} docs from {OUTPUT_DIR}")

    for doc in docs:
        h = file_hash(doc["text"])
        new_state[doc["id"]] = h

        if doc["id"] not in prev_state:
            added += 1
            delta_docs.append(doc)
        elif prev_state[doc["id"]] != h:
            updated += 1
            delta_docs.append(doc)
        else:
            skipped += 1

    if delta_docs:
        print(f"Uploading delta: {len(delta_docs)} docs")
        upload_pipeline(docs_override=delta_docs)
    else:
        print("No changes detected")

    save_state(new_state)

    print("\nDaily job completed")
    print(f"   Added   : {added}")
    print(f"   Updated : {updated}")
    print(f"   Skipped : {skipped}")


if __name__ == "__main__":
    main()
