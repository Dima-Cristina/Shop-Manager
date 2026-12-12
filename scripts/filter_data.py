import json
from pathlib import Path
from app.db import run_select

MIN_STOC = 25

sql="""
SELECT
    p.id_produs,
    p.nume_produs,
    p.stoc,
    SUM(p.stoc) AS stoc_total
FROM produs p
JOIN categorie c ON c.id_categorie = p.id_categorie
GROUP BY p.id_produs,p.nume_produs, p.stoc
HAVING p.stoc >= %s
ORDER BY p.nume_produs;
    """
rows=run_select(sql,(MIN_STOC,))

data=[]
for r in rows:
    data.append({
        "id": r[0],
        "nume": r[1],
        "stoc": int(r[2])
    })
out_path=Path("outputs") / "produse_filtrate.json"
out_path.parent.mkdir(parents=True, exist_ok=True)
out_path.write_text(json.dumps({
"stoc minim": MIN_STOC,
"results": data
}, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"JSON salvat: {out_path}")



