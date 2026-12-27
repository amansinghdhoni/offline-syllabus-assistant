"""Offline Q&A over one PDF: BM25 search + a small local model via Ollama."""
import argparse, re, requests
from pypdf import PdfReader
from rank_bm25 import BM25Okapi

OLLAMA = "http://localhost:11434"
MODEL = "qwen2.5:1.5b"   # 1.5B parameters, under the 4B limit
PROMPT = """Answer using ONLY the passages below. Cite the page like (p. 12).
If the passages do not contain the answer, reply exactly: NOT IN DOCUMENT

{context}

Question: {q}
Answer:"""

def words(text):
    return re.findall(r"[a-z0-9]+", text.lower())

def load(pdf, size):
    """Cut each page into overlapping pieces of `size` words, keeping the page number."""
    chunks = []
    for page, p in enumerate(PdfReader(pdf).pages, 1):
        w = (p.extract_text() or "").split()
        for i in range(0, len(w), size - size // 5):
            chunks.append((page, " ".join(w[i:i + size])))
    return chunks, BM25Okapi([words(t) for _, t in chunks])

def ask(q, chunks, index, k=3):
    scores = index.get_scores(words(q))
    top = sorted(range(len(chunks)), key=lambda i: -scores[i])[:k]
    hits = [chunks[i] for i in top]
    context = "\n\n".join(f"[page {p}] {t}" for p, t in hits)
    r = requests.post(f"{OLLAMA}/api/generate", timeout=600, json={
        "model": MODEL, "prompt": PROMPT.format(context=context, q=q),
        "stream": False, "options": {"temperature": 0, "num_ctx": 4096}})
    r.raise_for_status()
    return r.json()["response"].strip(), hits

if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--pdf", default="doc.pdf")
    a.add_argument("--chunk", type=int, default=300)
    args = a.parse_args()
    chunks, index = load(args.pdf, args.chunk)
    while q := input("\nQuestion (blank to quit): ").strip():
        answer, hits = ask(q, chunks, index)
        print("\n" + answer + "\n\nPassages used:")
        for page, text in hits:
            print(f"  p.{page}: {text[:200]}...")
