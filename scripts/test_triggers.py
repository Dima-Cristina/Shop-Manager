from app.db import run_execute, run_select
print("Test: Trigger before insert")
id_nou = run_select("SELECT MAX(id_detalii) FROM detalii_comanda;")[0][0] + 1
print("Inserare valida")
try:
    run_execute(
        "INSERT INTO detalii_comanda (id_detalii, id_comanda, id_produs, cantitate, pret) VALUES (%s, %s, %s, %s, %s);",
        (id_nou, 1, 2, 4, 100)
    )
    print("OK: Inserarea a reusit")
except Exception as e:
    print("EROARE (nu trebuia):", e)

id_nou += 1 # creste id-ul pentru a evita duplicate

print("Inserare invalida")
try:
    run_execute(
        "INSERT INTO detalii_comanda (id_detalii, id_comanda, id_produs, cantitate, pret) VALUES (%s, %s, %s, %s, %s);",
        (id_nou,2,3,1,50)
    )
    print("EROARE: Inserarea invalida a trecut(trigger NU functioneaza)")
except Exception as e:
    print("OK: Inserarea invalida a fost respinsa de trigger.", e)

id_nou += 1

print("Test: Trigger after insert")
run_execute(
    "INSERT INTO detalii_comanda (id_detalii, id_comanda, id_produs, cantitate, pret) VALUES (%s, %s, %s, %s, %s);",
    (id_nou, 3, 4, 2, 100)
)
print("Verificare stoc")
stoc_nou = run_select("SELECT stoc FROM produs WHERE id_produs = %s;", (4,))[0][0]
print(f"Stocul produsului cu id 4 dupa trigger: {stoc_nou}")
print("Test triggere finalizat")