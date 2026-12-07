=========================================================
ORDEN LOGICO DE EJECUCION SQL
=========================================================

1. FROM
2. JOIN
3. ON
4. WHERE
5. GROUP BY
6. HAVING
7. SELECT
8. DISTINCT
9. ORDER BY
10. LIMIT/OFFSET

=========================================================
SQL STANDARD - GUIA RAPIDA PARA NOTAS
=========================================================

1. SQL BASIC Y FILTER
---------------------------------------------------------

SELECT
Concepto: Selecciona columnas de una tabla.

SELECT nombre, salario
FROM empleados;

---------------------------------------------------------

FROM
Concepto: Indica la tabla origen de los datos.

SELECT *
FROM clientes;

---------------------------------------------------------

WHERE
Concepto: Filtra registros antes de cualquier agrupacion.

SELECT *
FROM empleados
WHERE salario > 10000;

---------------------------------------------------------

DISTINCT
Concepto: Elimina valores duplicados.

SELECT DISTINCT ciudad
FROM clientes;

---------------------------------------------------------

ORDER BY
Concepto: Ordena resultados.

SELECT *
FROM productos
ORDER BY precio DESC;

ASC = Ascendente (por defecto)
DESC = Descendente

---------------------------------------------------------

LIMIT
Concepto: Limita cantidad de filas devueltas.

SELECT *
FROM clientes
LIMIT 10;

---------------------------------------------------------

OFFSET
Concepto: Salta filas.

SELECT *
FROM clientes
LIMIT 10 OFFSET 20;

---------------------------------------------------------

AS (ALIAS)
Concepto: Renombra columnas o tablas temporalmente.

SELECT nombre AS cliente
FROM clientes;

SELECT *
FROM clientes AS c;

---------------------------------------------------------

OPERADORES DE COMPARACIÓN

=       Igual
<>      Diferente
!=      Diferente (muchos motores)
>       Mayor que
<       Menor que
>=      Mayor o igual
<=      Menor o igual

Ejemplo:

WHERE salario >= 15000

---------------------------------------------------------

OPERADORES LÓGICOS

AND     Todas las condiciones
OR      Al menos una condición
NOT     Niega condición

Ejemplo:

WHERE departamento = 'IT'
AND salario > 20000

---------------------------------------------------------

BETWEEN
Concepto: Rango inclusivo.

WHERE salario BETWEEN 10000 AND 20000

---------------------------------------------------------

IN
Concepto: Equivalente a multiples OR.

WHERE ciudad IN ('Tijuana','Mexicali','Ensenada')

---------------------------------------------------------

LIKE
Concepto: Busqueda por patrones(cuando se tiene palabras o numeros incompletos)

%  = cualquier cantidad de caracteres
_  = un solo caracter

WHERE nombre LIKE 'Juan%'  Busca textos que empiecen con "Juan"
WHERE nombre LIKE '%Juan'  Busca textos que terminen con "Juan"
WHERE nombre LIKE '%Juan%' Busca textos que contengan "Juan" en cualquier posicion


---------------------------------------------------------

IS NULL
Concepto: Busca valores vacios.

WHERE telefono IS NULL

---------------------------------------------------------

IS NOT NULL
Concepto: Busca valores no vacios.

WHERE telefono IS NOT NULL


=========================================================
2. AGREGACIÓN Y FUNCIONES
=========================================================

COUNT()
Concepto: Cuenta filas.

SELECT COUNT(*)
FROM clientes;

---------------------------------------------------------

SUM()
Concepto: Suma valores.

SELECT SUM(ventas)
FROM pedidos;

---------------------------------------------------------

AVG()
Concepto: Promedio.

SELECT AVG(salario)
FROM empleados;

---------------------------------------------------------

MIN()
Concepto: Valor mínimo.

SELECT MIN(precio)
FROM productos;

---------------------------------------------------------

MAX()
Concepto: Valor máximo.

SELECT MAX(precio)
FROM productos;

---------------------------------------------------------

GROUP BY
Concepto: Agrupa filas.

SELECT departamento,
       COUNT(*)
FROM empleados
GROUP BY departamento;

---------------------------------------------------------

HAVING
Concepto: Filtra grupos después del GROUP BY.

SELECT departamento,
       COUNT(*)
FROM empleados
GROUP BY departamento
HAVING COUNT(*) > 5;

---------------------------------------------------------

CASE
Concepto: Condiciones dentro del SELECT.

SELECT nombre,
       CASE
            WHEN salario > 20000 THEN 'ALTO'
            WHEN salario > 10000 THEN 'MEDIO'
            ELSE 'BAJO'
       END AS nivel
FROM empleados;

---------------------------------------------------------

FUNCIONES DE TEXTO

UPPER()      Mayúsculas
LOWER()      Minúsculas
TRIM()       Elimina espacios
LENGTH()     Longitud
SUBSTRING()  Extrae texto
CONCAT()     Une textos

Ejemplo:

SELECT UPPER(nombre)
FROM clientes;

---------------------------------------------------------

FUNCIONES NUMÉRICAS

ROUND()    Redondea
CEILING()  Redondeo hacia arriba
FLOOR()    Redondeo hacia abajo
ABS()      Valor absoluto

Ejemplo:

SELECT ROUND(precio,2)
FROM productos;

---------------------------------------------------------

FUNCIONES DE FECHA

CURRENT_DATE
CURRENT_TIME
CURRENT_TIMESTAMP

Ejemplo:

SELECT CURRENT_DATE;

=========================================================
3. JOINS Y SUBCONSULTAS
=========================================================

INNER JOIN
Concepto: Coincidencias en ambas tablas.

SELECT *
FROM pedidos p
INNER JOIN clientes c
ON p.id_cliente = c.id_cliente;

Nota: Lo que lleva despues del '.' en ON es la columna que relaciona a ambas tablas
---------------------------------------------------------

LEFT JOIN
Concepto: Todas las filas de la izquierda.

SELECT *
FROM clientes c
LEFT JOIN pedidos p
ON c.id_cliente = p.id_cliente;

Nota: Lo que lleva despues del '.' en ON es la columna que relaciona a ambas tablas
---------------------------------------------------------

RIGHT JOIN
Concepto: Todas las filas de la derecha.

SELECT *
FROM clientes c
RIGHT JOIN pedidos p
ON c.id_cliente = p.id_cliente;

Nota: Lo que lleva despues del '.' en ON es la columna que relaciona a ambas tablas
---------------------------------------------------------

FULL OUTER JOIN
Concepto: Todas las filas de ambas tablas.

SELECT *
FROM tablaA a
FULL OUTER JOIN tablaB b
ON a.id = b.id;

Nota: Lo que lleva despues del '.' en ON es la columna que relaciona a ambas tablas
---------------------------------------------------------

CROSS JOIN
Concepto: Producto cartesiano.

SELECT *
FROM colores
CROSS JOIN tallas;

---------------------------------------------------------

SELF JOIN
Concepto: Unioon de la misma tabla.

SELECT e.nombre,
       j.nombre
FROM empleados e
JOIN empleados j
ON e.jefe_id = j.id;

---------------------------------------------------------

SUBCONSULTA EN WHERE

SELECT *
FROM empleados
WHERE salario >
(
   SELECT AVG(salario)
   FROM empleados
);

---------------------------------------------------------

SUBCONSULTA EN FROM

SELECT *
FROM
(
   SELECT departamento,
          AVG(salario) AS promedio
   FROM empleados
   GROUP BY departamento
) t;

---------------------------------------------------------

EXISTS

SELECT *
FROM clientes c
WHERE EXISTS
(
   SELECT 1
   FROM pedidos p
   WHERE p.id_cliente = c.id_cliente
);

---------------------------------------------------------

NOT EXISTS

SELECT *
FROM clientes c
WHERE NOT EXISTS
(
   SELECT 1
   FROM pedidos p
   WHERE p.id_cliente = c.id_cliente
);

=========================================================
4. WINDOW SQL AVANZADO
=========================================================

OVER()
Concepto: Convierte una funcion en ventana.
(Window Function) es una funcion que realiza calculos sobre un conjunto 
de filas relacionadas ,sin agruparlas ni reducirlas a una sola fila.

SELECT nombre,
       salario,
       AVG(salario) OVER()
FROM empleados;

---------------------------------------------------------

ROW_NUMBER()
Concepto: Numero secuencial unico.

SELECT nombre,
       ROW_NUMBER()
       OVER(ORDER BY salario DESC)
FROM empleados;

---------------------------------------------------------

RANK()
Concepto: Ranking con saltos.

Salarios:
1000 -> 1
900  -> 2
900  -> 2
800  -> 4

---------------------------------------------------------

DENSE_RANK()
Concepto: Ranking sin saltos.

Salarios:
1000 -> 1
900  -> 2
900  -> 2
800  -> 3

---------------------------------------------------------

NTILE(n)
Concepto: Divide datos en grupos.

SELECT nombre,
       NTILE(4)
       OVER(ORDER BY salario)
FROM empleados;

---------------------------------------------------------

LAG()
Concepto: Valor anterior.

SELECT fecha,
       ventas,
       LAG(ventas)
       OVER(ORDER BY fecha)
FROM ventas;

---------------------------------------------------------

LEAD()
Concepto: Valor siguiente.

SELECT fecha,
       ventas,
       LEAD(ventas)
       OVER(ORDER BY fecha)
FROM ventas;

---------------------------------------------------------

FIRST_VALUE()
Concepto: Primer valor del grupo.

---------------------------------------------------------

LAST_VALUE()
Concepto: ultimo valor del grupo.

---------------------------------------------------------

PARTITION BY
Concepto: Divide datos en grupos sin agrupar filas.

SELECT nombre,
       departamento,
       AVG(salario)
       OVER(PARTITION BY departamento)
FROM empleados;

---------------------------------------------------------

SUM() OVER()

Concepto: Acumulados y totales.

SELECT fecha,
       ventas,
       SUM(ventas)
       OVER(ORDER BY fecha)
FROM ventas;

=========================================================
5. SQL AVANZADO
=========================================================

UNION
Concepto: Une resultados eliminando duplicados.

SELECT ciudad FROM clientesMX
UNION
SELECT ciudad FROM clientesUSA;

---------------------------------------------------------

UNION ALL
Concepto: Une resultados conservando duplicados.

SELECT ciudad FROM clientesMX
UNION ALL
SELECT ciudad FROM clientesUSA;

---------------------------------------------------------

INTERSECT
Concepto: Valores presentes en ambos conjuntos.

SELECT ciudad FROM tablaA
INTERSECT
SELECT ciudad FROM tablaB;

---------------------------------------------------------

EXCEPT
Concepto: Diferencia entre conjuntos.

SELECT ciudad FROM tablaA
EXCEPT
SELECT ciudad FROM tablaB;

---------------------------------------------------------

CTE - Common Table Expression

WITH ventas_totales AS
(
    SELECT cliente_id,
           SUM(total) AS ventas
    FROM pedidos
    GROUP BY cliente_id
)
SELECT *
FROM ventas_totales;

---------------------------------------------------------

CTE RECURSIVO

WITH RECURSIVE numeros AS
(
    SELECT 1
    UNION ALL
    SELECT n + 1
    FROM numeros
    WHERE n < 10
)
SELECT *
FROM numeros;

---------------------------------------------------------

VIEW

CREATE VIEW vw_ventas AS
SELECT *
FROM ventas;

Concepto: Tabla virtual.

---------------------------------------------------------

INDICE
Concepto: Mejora velocidad de busqueda.

CREATE INDEX idx_nombre
ON clientes(nombre);



---------------------------------------------------------

INSERT

INSERT INTO clientes
(id,nombre)
VALUES
(1,'Juan');

---------------------------------------------------------

UPDATE

UPDATE clientes
SET nombre = 'Pedro'
WHERE id = 1;

---------------------------------------------------------

DELETE

DELETE FROM clientes
WHERE id = 1;

---------------------------------------------------------

CREATE TABLE

CREATE TABLE empleados
(
   id INT,
   nombre VARCHAR(100)
);

---------------------------------------------------------

ALTER TABLE

ALTER TABLE empleados
ADD correo VARCHAR(100);

---------------------------------------------------------

DROP TABLE

DROP TABLE empleados;


TRUCO PARA ENTREVISTAS:

Filas:
FROM -> WHERE -> GROUP BY -> HAVING

Columnas:
SELECT

Presentación:
DISTINCT -> ORDER BY -> LIMIT
===================================================
TRUCOS AVANZADOS
===================================================

ENCUENTRA DUPLICADOS: Que valores se repiten en una columna

El tip, HAVING filtra despues de agrupar; WHERE, antes

SELECT cliente_id, COUNT(AS) veces
FROM clientes
GROUP BY cliente_id
HAVING COUNT(*) > 1;
---------------------------------------------------------

AVERIGUAR EL Top N: Las ventas top.

El tip, LIMIT despues de ORDER BY permite ver las filas
mas altas de una columnas

SELECT *
FROM pedidos
ORDER BY monto DESC
LIMIT 3;
---------------------------------------------------------

REMPLAZAR LOS null: Coloca un valor por defecto en donde no ohay dato

El tip, COALESCE devuelve el primer valor que no sea NULL

SELECT pedido_id
COALESCE(ingreso, 0) AS ingreso
FROM ventas;
---------------------------------------------------------

CREAR CATEGORIAS CON CASE WHEN: Convierte un numero en un segmento de negocio
El tip, se evalua en orden, la primera condicion que cumpla gana

SELECT pedido_id, monto,
CASE WHEN monto >= 1000 THEN 'Alto'
     WHEN monto >= 500  THEN 'Medio'
     ELSE 'Bajo' END AS segmento
FROM Pedidos;
---------------------------------------------------------

CUENTA VALORES UNICOS: Cuantos distintos hay, no cuantas filas

El tip: 6 Compras, pero solo 4 clientes; no es lo mismo

SELECT COUNT(*) AS filas  
       COUNT(DISTINCT cliente_id) AS clientes
FROM compras;
---------------------------------------------------------

PORCENTAJE DEL TOTAL: Cuanto aporta cada grupo al total

El tip: SUM(monto) OVER() es el gran total de todos los grupos

SELECT categoria, SUM(monto) AS total,
     ROUND(100.0 * SUM(monto))
     / SUM(SUM(monto) OVER (), 1) AS productos
FROM ventas
GROUP BY categoria
ORDER BY total DESC;
---------------------------------------------------------

TOTAL ACUMULADO: La suma que va creciendo fila por fila

El tip: Agrega PARTITION BY para reiniciarlo por ano o por tienda

SELECT mes, ventas,
   SUM(ventas) OVER (ORDER BY mes)
   AS Acumulado
FROM Ventas_mes;

