"""Load AsterCart policy Markdown into LangChain Documents with stable IDs."""
from pathlib import Path
from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_astercart_chunks(root: Path, chunk_size: int = 500,
                          chunk_overlap: int = 100) -> list[Document]:
    if not root.is_dir():
        raise FileNotFoundError(f"AsterCart knowledge base not found: {root}")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size, chunk_overlap=chunk_overlap,
        separators=["\n## ", "\n### ", "\n\n", "\n", " "]
    )
    result: list[Document] = []
    for path in sorted(root.rglob("*.md")):
        if path.name.lower() == "readme.md":
            continue
        relative_source = path.relative_to(root).as_posix()
        raw = path.read_text(encoding="utf-8")
        if not raw.startswith("---\n") or "\n---\n" not in raw[4:]:
            raise ValueError(f"Missing YAML frontmatter: {relative_source}")
        header, body = raw[4:].split("\n---\n", 1)
        # Corpus uses simple single-line scalar frontmatter; no dependency on PyYAML.
        meta = {}
        for line in header.splitlines():
            if ":" in line:
                key, value = line.split(":", 1)
                meta[key.strip()] = value.strip().strip("'\"")
        if not meta.get("doc_id"):
            raise ValueError(f"Missing doc_id: {relative_source}")
        meta["source"] = relative_source
        text = f"Policy {meta['doc_id']}: {meta.get('title', '')}\n\n{body.strip()}"
        for i, chunk in enumerate(splitter.split_text(text)):
            result.append(Document(
                page_content=chunk,
                metadata={**meta, "chunk_id": f"{meta['doc_id']}::chunk-{i:03d}"}
            ))
    return result
