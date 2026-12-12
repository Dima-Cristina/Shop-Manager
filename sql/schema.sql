CREATE TABLE IF NOT EXISTS client(
id_client INT AUTO_INCREMENT PRIMARY KEY,
username VARCHAR(50) NOT NULL UNIQUE,
password VARCHAR(100) NOT NULL,
nume VARCHAR(50) NOT NULL,
prenume VARCHAR(50) NOT NULL,
mail VARCHAR(255) NOT NULL UNIQUE,
telefon VARCHAR(25) NOT NULL UNIQUE,
data_inregistrare TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS categorie(
id_categorie INT AUTO_INCREMENT PRIMARY KEY,
nume_categorie VARCHAR(50) NOT NULL,
descriere VARCHAR(100)
);

CREATE TABLE IF NOT EXISTS produs(
id_produs INT AUTO_INCREMENT PRIMARY KEY,
descriere VARCHAR(100),
nume_produs VARCHAR(50) NOT NULL,
stoc INT NOT NULL,
pret DECIMAL(10,2) NOT NULL,
id_categorie INT NOT NULL,
FOREIGN KEY(id_categorie) REFERENCES categorie(id_categorie)
);

CREATE TABLE IF NOT EXISTS user_log (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    action VARCHAR(100) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES client(id_client)
);

CREATE TABLE IF NOT EXISTS comanda(
    id_comanda INT AUTO_INCREMENT PRIMARY KEY,
    id_client INT NOT NULL,
    total INT NOT NULL,
    data_comanda TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status VARCHAR(50),
    FOREIGN KEY(id_client) REFERENCES client(id_client)
);

CREATE TABLE IF NOT EXISTS detalii_comanda(
    id_detalii INT AUTO_INCREMENT PRIMARY KEY,
    id_comanda INT NOT NULL,
    id_produs INT NOT NULL,
    cantitate INT NOT NULL,
    pret DECIMAL(10,2) NOT NULL,
    FOREIGN KEY(id_comanda) REFERENCES comanda(id_comanda) ON DELETE CASCADE,
    FOREIGN KEY(id_produs) REFERENCES produs(id_produs)
);

CREATE TABLE IF NOT EXISTS plata(
    id_plata INT AUTO_INCREMENT PRIMARY KEY,
    id_comanda INT NOT NULL UNIQUE,
    suma INT NOT NULL,
    status_plata VARCHAR(50),
    metoda_plata VARCHAR(50) NOT NULL,
    data_plata TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(id_comanda) REFERENCES comanda(id_comanda)
);
