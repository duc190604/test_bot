from pathlib import Path
import frontmatter

def load_markdown_files(folder="../part1/output"):
    docs = []
    folder_path = Path(folder)

    for path in folder_path.glob("*.md"):
        post = frontmatter.load(path)

        docs.append({
            "id": path.stem,
            "title": post.get("title", ""),
            "url": post.get("url", ""),
            "updated_at": post.get("updated_at", ""),
            "text": post.content
        })

    return docs
