"""python evaluate.py --chunk 300  -> results_300.csv ; after marking: python evaluate.py --report results_300.csv"""
import argparse, csv, time, psutil, requests, app

def run(pdf, size):
    chunks, index = app.load(pdf, size)
    qs = list(csv.DictReader(open("questions.csv", encoding="utf-8")))
    assert all(x["question"].strip() for x in qs), "Fill in every question in questions.csv first"
    app.ask("warm up", chunks, index)  # keep model loading out of the timings
    rows = []
    for x in qs:
        start = time.time()
        answer, hits = app.ask(x["question"], chunks, index)
        secs = round(time.time() - start, 2)
        refused = "NOT IN DOCUMENT" in answer.upper()
        absent = x["type"] == "absent"
        rows.append({**x, "answer": answer, "pages": " ".join(str(p) for p, _ in hits), "seconds": secs,
                     "correct": int(refused) if absent else ("0" if refused else ""),
                     "made_up": int(not refused) if absent else ("0" if refused else "")})
        print(x["id"], secs, "s")
    models = requests.get(app.OLLAMA + "/api/ps").json()["models"]
    mb = (sum(m["size"] for m in models) + psutil.Process().memory_info().rss) / 1e6
    for r in rows:
        r["memory_mb"] = round(mb)
    with open(f"results_{size}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, rows[0].keys()); w.writeheader(); w.writerows(rows)
    print("Now open the CSV and fill the blank 'correct' and 'made_up' cells with 1 or 0.")

def report(path):
    rows = list(csv.DictReader(open(path, encoding="utf-8-sig")))
    assert all(r["correct"] != "" and r["made_up"] != "" for r in rows), "Some cells are still unmarked"
    n = len(rows)
    for t in ("easy", "hard", "absent"):
        g = [r for r in rows if r["type"] == t]
        print(f"{t}: {sum(int(r['correct']) for r in g)}/{len(g)} correct")
    print(f"accuracy: {100 * sum(int(r['correct']) for r in rows) / n:.0f}%")
    print(f"made up: {sum(int(r['made_up']) for r in rows)}/{n}")
    print(f"avg time: {sum(float(r['seconds']) for r in rows) / n:.2f}s, memory: {rows[0]['memory_mb']} MB")

if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--pdf", default="doc.pdf")
    a.add_argument("--chunk", type=int, default=300)
    a.add_argument("--report")
    args = a.parse_args()
    report(args.report) if args.report else run(args.pdf, args.chunk)
