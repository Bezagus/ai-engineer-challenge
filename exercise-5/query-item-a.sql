SELECT t.nro_tarjeta
FROM Tarjeta t
WHERE
    t.id_titular IN (
        SELECT t2.id_titular
        FROM Compra c
        JOIN Tarjeta t2 ON c.nro_tarjeta = t2.nro_tarjeta
        WHERE c.fecha_compra >= DATE_SUB(NOW(), INTERVAL 1 MONTH)
          AND c.rubro IN ('FARMACIA', 'SUPERMERCADOS')
        GROUP BY t2.id_titular
        HAVING SUM(c.monto) >= 5000
    )
    AND
    t.nro_tarjeta NOT IN (
        SELECT DISTINCT c.nro_tarjeta
        FROM Compra c
        WHERE c.fecha_compra >= DATE_SUB(NOW(), INTERVAL 1 MONTH)
    );