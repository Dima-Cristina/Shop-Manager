import json
from pathlib import Path
from app.db import run_select

sql = """
SELECT
    p.id_produs,
    p.descriere,
    p.nume_produs,
    p.stoc,
    p.pret,
    c.id_categorie,
    COUNT(p.id_produs) OVER() AS total_produse,
    SUM(p.pret) OVER() AS suma_preturi
FROM produs p
LEFT JOIN categorie c ON c.id_categorie = p.id_categorie
GROUP BY p.id_produs,p.nume_produs
ORDER BY p.id_produs;
"""

rows = run_select(sql)

data = []
for r in rows:
    data.append({
        "id": r[0],
        "descriere": r[1],
        "nume": r[2],
        "stoc": int(r[3]) if r[3] is not None else 0,
        "pret": int(r[4]) if r[4] is not None else 0.0,
        "categorie": r[5],
        "total_produse": r[6],
        "suma_preturi": float(r[7]) if r[7] is not None else 0.0
    })

out_path = Path("outputs") / "produse.json"
out_path.parent.mkdir(exist_ok=True)

out_path.write_text(
    json.dumps(data, indent=2, ensure_ascii=False),
    encoding="utf-8"
)

print(f"JSON salvat: {out_path}")
