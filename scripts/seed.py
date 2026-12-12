import random
from faker import Faker
from app.db import run_execute, run_select

fake = Faker()

NUM_USERS = 80
NUM_PRODUCTS = 120
NUM_LOGS = 200

print("Cream user admin si student1")

run_execute(
    """INSERT INTO client (username, password, nume, prenume, mail, telefon)
       VALUES (%s, %s, %s, %s, %s, %s);""",
    ("admin", "admin123", "Admin", "Admin", "admin@mail.com", 78572671)
)

run_execute(
    """INSERT INTO client (username, password, nume, prenume, mail, telefon)
       VALUES (%s, %s, %s, %s, %s, %s);""",
    ("student1", "student123", "Student", "Test", "student@mail.com", 72549816)
)

print("Generam utilizatori random")

simple_passwords = [
    "ananas", "parola123", "qwerty", "student123",
    "password", "abc123", "test123", "letmein"
]

for _ in range(NUM_USERS):
    username = fake.user_name() + str(random.randint(1, 999))
    password = random.choice(simple_passwords)
    nume = fake.last_name()
    prenume = fake.first_name()
    email = fake.unique.email()
    telefon = fake.phone_number()

    run_execute(
        """INSERT INTO client (username, password, nume, prenume, mail, telefon)
           VALUES (%s, %s, %s, %s, %s, %s);""",
        (username, password, nume, prenume, email, telefon)
    )

print("Generam categorii")

categorii = [
    ("Laptopuri", "Laptopuri si accesorii"),
    ("Periferice", "Mouse, tastaturi etc"),
    ("Monitoare", "Display-uri"),
    ("Cabluri", "Cabluri si adaptoare"),
    ("Componente", "Piese PC")
]

for nume, descriere in categorii:
    run_execute(
        "INSERT INTO categorie (nume_categorie, descriere) VALUES (%s, %s);",
        (nume, descriere)
    )

print("Generam produse")

categorii_db = run_select("SELECT id_categorie FROM categorie;")

for _ in range(NUM_PRODUCTS):
    id_categorie = random.choice(categorii_db)[0]
    nume_produs = fake.word().capitalize() + " " + fake.company()
    descriere = fake.sentence(nb_words=6)
    stoc = random.randint(0, 200)
    pret = round(random.uniform(10, 5000), 2)

    run_execute(
        """INSERT INTO produs (nume_produs, descriere, stoc, pret, id_categorie)
           VALUES (%s, %s, %s, %s, %s);""",
        (nume_produs, descriere, stoc, pret, id_categorie)
    )

print("Generam user logs")

users = run_select("SELECT id_client FROM client;")

actions = [
    "login",
    "logout",
    "view_product",
    "add_to_cart",
    "delete_account",
    "update_profile"
]

for _ in range(NUM_LOGS):
    user_id = random.choice(users)[0]
    action = random.choice(actions)

    run_execute(
        """INSERT INTO user_log (user_id, action)
           VALUES (%s, %s);""",
        (user_id, action)
    )


print("Generam comenzi si detalii comanda")

NUM_ORDERS = 60
order_ids = []
for _ in range(NUM_ORDERS):
    id_client = random.choice(users)[0]
    status = random.choice(["plasata", "in procesare", "finalizata", "anulata"])
    run_execute(
        """INSERT INTO comanda (id_client, total, status) VALUES (%s, %s, %s);""",
        (id_client, 0, status)
    )

order_ids = run_select("SELECT id_comanda FROM comanda;")
products = run_select("SELECT id_produs, pret FROM produs;")

for order in order_ids:
    id_comanda = order[0]
    num_items = random.randint(1, 5)
    produse_alease = random.sample(products, min(num_items, len(products)))
    total = 0
    for prod in produse_alease:
        id_produs, pret = prod
        cantitate = random.randint(1, 25)
        total += pret * cantitate
        run_execute(
            """INSERT INTO detalii_comanda (id_comanda, id_produs, cantitate, pret) VALUES (%s, %s, %s, %s);""",
            (id_comanda, id_produs, cantitate, pret)
        )
    run_execute(
        "UPDATE comanda SET total = %s WHERE id_comanda = %s;",
        (int(total), id_comanda)
    )

print("Date generate corect pentru noua schema!")