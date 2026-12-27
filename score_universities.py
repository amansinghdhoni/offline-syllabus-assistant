"""Scores private universities for AI-campus fit. Data: NIRF 2025 Overall, copied from sgeducation.co.in/rankings/overall/"""
import csv
# name, city, TLR, RPC, GO, PR, engineering fit (our judgement: 1 core, 0.5 mixed, 0 health-focused)
DATA = """Manipal Academy of Higher Education|Manipal|79.44|61.76|78.52|20.28|0.5
BITS Pilani|Pilani|72.16|63.27|77.74|27.41|1
Amrita Vishwa Vidyapeetham|Coimbatore|76.85|51.06|81.91|30.67|1
Vellore Institute of Technology|Vellore|60.55|59.53|83.42|41.16|1
SRM Institute of Science and Technology|Chennai|70.31|54.56|82.47|20.28|1
Saveetha Institute of Medical and Technical Sciences|Chennai|76.12|56.28|73.63|6.42|0
Siksha 'O' Anusandhan|Bhubaneswar|75.45|42.48|77.23|28.87|0.5
KIIT|Bhubaneswar|74.01|43.99|80.53|8.46|1
Chandigarh University|Mohali|65.11|49.13|78.05|22.48|1
Amity University|Noida|62.88|55.83|74.32|7.11|0.5
JSS Academy of Higher Education and Research|Mysuru|76.72|35.68|71.51|14.64|0
Symbiosis International|Pune|73.49|38.34|72.97|23.19|0.5
Thapar Institute of Engineering and Technology|Patiala|68.42|45.12|72.16|11.36|1
KL University|Vaddeswaram|69.03|45.33|73.12|3.89|1
Kalasalingam Academy|Krishnankoil|70.43|36.39|74.68|10.42|1
Lovely Professional University|Phagwara|58.10|49.40|69.31|23.88|1
SASTRA|Thanjavur|71.76|36.50|74.04|8.46|1
UPES|Dehradun|62.97|45.60|60.78|19.52|1
Dr. D. Y. Patil Vidyapeeth|Pune|74.43|27.91|65.77|25.46|0
Graphic Era University|Dehradun|60.52|41.01|62.97|30.47|1
Datta Meghe Institute|Wardha|68.47|38.55|61.69|0.41|0
Shiv Nadar University|Greater Noida|72.19|26.47|65.82|13.78|1
Bharath Institute of Higher Education|Chennai|71.35|21.13|70.62|8.46|0.5
Sathyabama Institute|Chennai|61.34|31.31|68.96|9.13|1
NMIMS|Mumbai|72.53|26.72|65.25|3.89|0.5
Christ University|Bengaluru|56.19|28.34|65.44|37.84|0.5
Manipal University Jaipur|Jaipur|63.48|33.80|64.04|7.11|1"""
rows = []
for line in DATA.splitlines():
    name, city, *v = line.split("|")
    tlr, rpc, go, pr, eng = map(float, v)
    score = .30*rpc + .25*eng*100 + .20*go + .15*tlr + .10*pr
    rows.append([name, city, tlr, rpc, go, pr, eng, round(score, 2)])
rows.sort(key=lambda r: -r[-1])
with open("university_scores.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["rank","university","city","TLR","RPC","GO","perception","engineering_fit","score"])
    w.writerows([i, *r] for i, r in enumerate(rows[:25], 1))
for i, r in enumerate(rows[:5], 1): print(i, r[0], r[-1])
