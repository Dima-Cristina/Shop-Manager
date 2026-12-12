import json
from pathlib import Path
from app.db import run_select

sql="""
SELECT
    p.stoc,
    COUNT(*) AS stoc_count,
    AVG(p.pret) AS avg_pret
FROM produs p
GROUP BY p.stoc
ORDER BY stoc_count DESC;
    """
rows=run_select(sql)

data=[]
for r in rows:
    data.append({
        "stoc": r[0],
        "stoc_Count": r[1],
        "avg_pret": float(r[2]) if r[2] is not None else 0.0
    })
out_path=Path("outputs") / "stoc_stats.json"
out_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
print(f"JSON salvat: {out_path}")