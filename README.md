# Offline syllabus assistant
Answers questions about one PDF on your own laptop and shows the pages used. After setup, nothing leaves the machine.

## Run it
1. Install [Ollama](https://ollama.com), then `ollama pull qwen2.5:1.5b` (about 1 GB).
2. `pip install -r requirements.txt`
3. Save a public document of 40+ pages as `doc.pdf`.
4. `python app.py`

## Measure it
    python evaluate.py --chunk 300
    python evaluate.py --chunk 150
Mark the blank cells, then `python evaluate.py --report results_300.csv` (and 150).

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
