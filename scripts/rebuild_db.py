from app.db import run_execute
from scripts.create_tables import create_tables


print("Stergem tabelele existente (daca exista)")
run_execute("DROP TABLE IF EXISTS plata;")
run_execute("DROP TABLE IF EXISTS detalii_comanda;")
run_execute("DROP TABLE IF EXISTS comanda;")
run_execute("DROP TABLE IF EXISTS user_log;")
run_execute("DROP TABLE IF EXISTS produs;")
run_execute("DROP TABLE IF EXISTS categorie;")
run_execute("DROP TABLE IF EXISTS client;")

print("Creez tabelele din schema sql...")
create_tables()

print("Rebuild gata!")