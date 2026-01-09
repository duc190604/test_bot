# Take Home Test

## Overview
This project implements a minimal OptiBot-like pipeline.

- Part 1: Scrape OptiSigns Help Center articles and convert them to Markdown
- Part 2: Chunk documents and upload them to an OpenAI Vector Store via API
- Part 3: Daily job that re-scrapes content, detects changes, and uploads only deltas

---

## Setup

### Requirements
- Python 3.11+
- Docker
- OpenAI API Key

Create a `.env` file in part2:

```env
OPENAI_API_KEY=your_api_key
VECTOR_STORE_ID=vs_xxx
```

---

## Run Locally

### Part 1 – Scraper
```bash
cd part1
pip install -r requirements.txt
python main.py
```

Markdown files are saved to `part1/output/`.

---

### Part 2 – Vector Store Ingestion
```bash
cd part2
pip install -r requirements.txt
python main.py
```

Chunks documents and uploads them to an OpenAI Vector Store.

---

### Part 3 – Daily Job - Run with Docker
```bash
docker build -t test_bot -f part3/Dockerfile .

docker run --rm -v optibot-state:/app/part3 -e OPENAI_API_KEY=your_api_key -e VECTOR_STORE_ID=vs_xxx test_bot
```

The container runs once and exits.

---

## Chunking Strategy
Documents are split into ~500-token chunks.  
Each chunk includes article metadata (URL and title) to support cited answers.

---

## Daily Job Logs
The daily job is deployed on DigitalOcean App Platform.

Logs for the most recent execution of the daily job are available at:

```
https://cloud.digitalocean.com/apps/c3996874-010f-4969-9e49-e6ea55e3479a/jobs/cd6a76aa-2aa2-4cc4-bd00-b17a1e5eebd0
```
![Ocean logs](./screenshots/Screenshot_log_ocean.png)
---

## Playground Verification (Note)

Due to recent changes in OpenAI’s billing policy, creating and querying an Assistant via the Playground UI now requires a paid account with active credit.

For this reason, a Playground screenshot is not included in this submission.

Instead, the following verifications are provided:

- Terminal logs demonstrating successful API-based uploads of documents and chunks to the OpenAI Vector Store.
- Vector Store creation and file attachments confirmed through API responses and runtime logs.

The ingestion pipeline strictly follows the assignment requirements:

- Documents are uploaded programmatically via the OpenAI API (no UI drag-and-drop).
- Files are attached to a Vector Store.
- Article metadata (URL and title) is embedded with each chunk to support citation-based answers.

With an active Playground session, an Assistant can be attached to the generated Vector Store and will answer questions strictly based on the uploaded documentation.

See attached screenshots:
- Terminal upload logs
![Terminal upload logs](./screenshots/Screenshot_terminal_part2.png)
- Vector Store creation and storage confirmation
![Vector Store creation and storage confirmation](./screenshots/Screenshot_storage_part2.png)
