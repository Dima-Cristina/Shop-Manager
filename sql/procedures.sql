DROP PROCEDURE IF EXISTS create_order;
-- PROC_END

CREATE PROCEDURE create_order(IN p_user_id INT, IN p_items_json JSON)
BEGIN
    DECLARE v_order_id INT;
    DECLARE v_i INT DEFAULT 0;
    DECLARE v_len INT DEFAULT 0;
    DECLARE v_nume VARCHAR(50);
    DECLARE v_qty INT;
    DECLARE v_product_id INT;
    DECLARE v_pret DECIMAL(10,2);
    DECLARE v_total DECIMAL(10,2) DEFAULT 0;

    -- 1) Cream comanda
    INSERT INTO comanda(id_client, total) VALUES (p_user_id, 0);
    SET v_order_id = LAST_INSERT_ID();

    -- 2) Parcurgem array-ul JSON
    SET v_len = JSON_LENGTH(p_items_json);

    WHILE v_i < v_len DO
        SET v_nume = JSON_UNQUOTE(JSON_EXTRACT(p_items_json, CONCAT('$[', v_i, '].nume')));
        SET v_qty = JSON_EXTRACT(p_items_json, CONCAT('$[', v_i, '].qty'));

        -- luam product_id si pret dupa nume
        SELECT id_produs, pret INTO v_product_id, v_pret FROM produs WHERE nume_produs = v_nume LIMIT 1;

        -- Calculam totalul pentru acest item
        SET v_total = v_total + (v_pret * v_qty);

        -- Inseram item cu pret
        INSERT INTO detalii_comanda(id_comanda, id_produs, cantitate, pret)
        VALUES (v_order_id, v_product_id, v_qty, v_pret);

        SET v_i = v_i + 1;
    END WHILE;

    -- 3) Actualizam totalul comenzii
    UPDATE comanda SET total = v_total WHERE id_comanda = v_order_id;

    -- 4) Returnam order_id
    SELECT v_order_id AS id_comanda;
END
-- PROC_END