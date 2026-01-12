# ¿Qué se obtiene como resultado?
La query devuelve el DNI de todas las personas que tienen un abuelo paterno de sexo MASCULINO

# ¿Quienes son P1, P2 y P3?
- P1: es la persona principal
- P2: Es el padre de P1
- P3: Es el abuelo paterno por que filtra por `P3.sexo = 'MASCULINO` 

# Extra 
le agregaria un `AND P1.partition_date = 'la fecha'`

```SELECT P1.dni, COUNT(DISTINCT P2.id)
FROM Persona P1
JOIN Persona P2 ON P1.id_padre = P2.id AND P2.partition_date = P1.partition_date
JOIN Persona P3 ON P2.id_padre = P3.id AND P3.partition_date = P1.partition_date
WHERE P3.sexo = 'MASCULINO'
  AND P1.partition_date = '2026-01-12'
GROUP BY P1.dni;