DROP TRIGGER IF EXISTS trg_qty_order;
-- TRIGGER_END
CREATE TRIGGER trg_qty_order
BEFORE INSERT ON detalii_comanda
FOR EACH ROW
BEGIN
    IF NEW.cantitate>3 THEN
        UPDATE plata
        SET suma=suma-50
        WHERE id_comanda=NEW.id_comanda;
    end if;
end;
-- TRIGGER_END

DROP TRIGGER IF EXISTS trg_update_stoc;
-- TRIGGER_END

CREATE TRIGGER trg_update_stoc
    AFTER INSERT ON detalii_comanda
    FOR EACH ROW
    BEGIN
        UPDATE produs
        SET stoc=stoc-NEW.cantitate
        WHERE id_produs=NEW.id_produs;
    end;
-- TRIGGER END