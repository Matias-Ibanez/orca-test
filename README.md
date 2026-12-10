# Calculadora en Python

Calculadora básica con funciones para sumar, restar, multiplicar y dividir. Solo necesitás Python 3. Las pruebas usan `unittest`, que forma parte de la biblioteca estándar.

## Estructura del proyecto

| Archivo | Contenido |
| --- | --- |
| `calculator.py` | Funciones `add`, `subtract`, `multiply` y `divide`. |
| `test_calculator.py` | Pruebas unitarias para las cuatro operaciones. |
| `README.md` | Ejemplos de uso e instrucciones para ejecutar las pruebas. |

## Ejemplos de uso

Desde la raíz del proyecto, abrí el intérprete con `python3` e importá las funciones.

```pycon
>>> from calculator import add, subtract, multiply, divide
>>> add(7, 3)
10
>>> subtract(7, 3)
4
>>> multiply(7, 3)
21
>>> divide(7, 2)
3.5
```

## Ejecutar las pruebas

Desde la raíz del proyecto, ejecutá este comando para ver el resultado de cada prueba.

```bash
python3 -m unittest -v test_calculator
```
