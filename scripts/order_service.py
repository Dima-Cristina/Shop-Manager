import json
from app.db import get_connection, run_select

print("ORDER SERVICE")

user_id = run_select("SELECT id_client FROM client WHERE username=%s;", ("admin",))[0][0]

items = [
    {"nume": "Bed Dominguez-Patel", "qty": 2},
    {"nume": "Cup Barry, Carter and Jenkins", "qty": 1},
    {"nume": "Same Flowers PLC", "qty": 3},
]
items_json = json.dumps(items)

print("Apelam procedura create_order...")

conn = get_connection()
cur = conn.cursor()

try:
    cur.execute("CALL create_order(%s, %s);", (user_id, items_json))

    row = cur.fetchone()
    order_id = row[0]

    while cur.nextset():
        if cur.description is not None:
            cur.fetchall()

    conn.commit()
    print("OK: Comanda creata. order_id =", order_id)

finally:
    cur.close()
    conn.close()

print("\nVerificare in DB (order_items):")
rows = run_select("""
SELECT dc.id_detalii, p.id_produs, p.nume_produs, dc.cantitate
FROM detalii_comanda dc
JOIN produs p ON p.id_produs = dc.id_produs
WHERE dc.id_comanda = %s
ORDER BY p.id_produs;
""", (order_id,))

for r in rows:
    print(r)
