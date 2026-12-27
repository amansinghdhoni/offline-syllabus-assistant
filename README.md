# Offline syllabus assistant

Answers questions about one PDF on your own laptop and shows the pages it used. After the one-time setup, nothing leaves your machine.

## Quick setup (under 5 minutes)

You need Python 3.10+ and about 2 GB of free disk space.

### 1. Clone the repo
```bash
git clone https://github.com/amansinghdhoni/offline-syllabus-assistant.git
cd offline-syllabus-assistant
```

### 2. Install Ollama and pull the model
- Download and install Ollama from https://ollama.com (Windows / macOS) or run `curl -fsSL https://ollama.com/install.sh | sh` on Linux.
- Pull the local model (about 1 GB, under the 4B limit):
```bash
ollama pull qwen2.5:1.5b
```

If Ollama isn't running automatically, start it in a separate terminal:
```bash
ollama serve
```

*(Optional, Windows: to keep models on another drive like `F:`, set `OLLAMA_MODELS` before starting/pulling:)*
```powershell
$env:OLLAMA_MODELS = "F:\ollama_models"
ollama serve
```

### 3. Install Python dependencies
Using a virtual environment is optional but cleaner.

Windows (PowerShell):
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 4. Run it
A sample public PDF (`doc.pdf`, AICTE AI & DS UG curriculum) is already included. To use your own PDF (40+ pages recommended), replace `doc.pdf` or pass `--pdf path/to/file.pdf`.

```bash
python app.py
```

Optional flags:
```bash
python app.py --pdf doc.pdf --chunk 300
```

Press Enter on a blank question to quit. Turn off Wi-Fi if you want to verify it runs fully offline.

### Troubleshooting
- **Connection refused on `localhost:11434`**: run `ollama serve` in another terminal and keep it open.
- **Model not found**: run `ollama pull qwen2.5:1.5b` (make sure `OLLAMA_MODELS` matches if you set a custom folder).
- **`pip` / `python` not found**: try `python3` and `pip3` on macOS/Linux, or `py` on Windows.
- **Slow answers on CPU**: normal for a laptop without a GPU; answers take longer than on GPU.

## Measure it
Run the evaluation against `questions.csv` with two chunk sizes:
```bash
python evaluate.py --chunk 300
python evaluate.py --chunk 150
```
Open `results_300.csv` and `results_150.csv`, fill the blank `correct` and `made_up` cells with `1` or `0` (absent questions are auto-marked), then print the summaries:
```bash
python evaluate.py --report results_300.csv
python evaluate.py --report results_150.csv
```

Results on the included `doc.pdf` and `questions.csv` (RTX 3060 Laptop GPU, `qwen2.5:1.5b`):

| Chunk size | Easy | Hard | Absent | Accuracy | Made up | Avg time | Memory |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 300 | 7/10 | 7/10 | 5/5 | 76% | 5/25 | 2.47s | 1234 MB |
| 150 | 6/10 | 6/10 | 5/5 | 68% | 5/25 | 2.41s | 1235 MB |

Chunk 300 scored higher because larger chunks keep tables and course headers together.

## University list
`python score_universities.py` writes `university_scores.csv`.

Score = 30% research (RPC) + 25% engineering fit + 20% graduate outcomes + 15% teaching resources + 10% perception.
- Research: can faculty run and supervise AI work?
- Engineering fit: are there enough technical students to use it? This is a manual 0 / 0.5 / 1 judgement.
- Outcomes: does the university deliver placements and degrees, which AI tools aim to improve?
- Teaching resources: faculty, money and infrastructure to adopt it.
- Perception: whether other campuses would follow its lead.

Limits: NIRF 2025 data only (includes only institutions in its Overall top 100), taken from a third-party copy of the NIRF table. It does not measure existing AI spending or data-privacy readiness.

## AI tools used
Used Claude and Gemini wherever needed.

## Why the top five
1. BITS Pilani: strongest research score of the engineering-core group (63.27), so there are people to build on the tool.
2. VIT: graduate outcomes 83.42 and the highest perception of the five (41.16), a visible first adopter.
3. Amrita: highest teaching resources of the five (76.85) with strong outcomes (81.91).
4. SRM: outcomes 82.47 and research 54.56; perception (20.28) holds it below the first three.
5. Chandigarh University: balanced (research 49.13, outcomes 78.05), a clear step behind the top four.

Manipal (MAHE) has higher research than most of these but drops because it is a mixed, health-heavy university (fit 0.5).
