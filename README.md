# Calculadora en Python v2

Podés usar la calculadora desde el navegador, desde Python o desde la terminal. Solo necesitás Python 3. Las pruebas usan `unittest`, que viene con la biblioteca estándar.

## Uso desde el navegador

Ejecutá `python3 -m calculator_web` y abrí [la calculadora local](http://127.0.0.1:8000/). Iniciá sesión con el usuario de demostración `demo` y la contraseña `calcula123`. También podés probar con `ana` y `calcula456`.

Elegí una operación, ingresá los operandos y calculá el resultado. Para la raíz cuadrada alcanza con un operando. Podés cerrar la sesión desde la calculadora. Las cuentas son simuladas y las sesiones se guardan en memoria hasta que cierres sesión o detengas el servidor con Ctrl+C.

## Estructura del proyecto

| Archivo | Contenido |
| --- | --- |
| `calculator.py` | Funciones para las siete operaciones. |
| `calculator_cli.py` | Interfaz de línea de comandos. |
| `calculator_web.py` | Servidor HTTP local, sesiones y API de cálculo. |
| `web/` | Interfaz web en español. |
| `test_calculator_web.py` | Pruebas de integración por HTTP. |
| `test_calculator.py` | Pruebas unitarias de la API. |
| `test_calculator_cli.py` | Pruebas de la CLI. |
| `README.md` | Documentación y ejemplos de uso. |

## API de Python

| Función | Qué hace |
| --- | --- |
| `add(a, b)` | Suma `a + b`. |
| `subtract(a, b)` | Resta `a - b`. |
| `multiply(a, b)` | Multiplica `a * b`. |
| `divide(a, b)` | Divide `a / b`. |
| `power(a, b)` | Eleva `a` a `b` en los números reales con `math.pow(a, b)`. |
| `sqrt(a)` | Calcula la raíz cuadrada real de `a` con `math.sqrt(a)`. |
| `modulo(a, b)` | Calcula el resto con el operador `a % b` de Python. |

Dividir o calcular el resto con divisor cero lanza `ZeroDivisionError`. La raíz cuadrada de un número negativo y una potencia como `power(-4, 0.5)` lanzan `ValueError`.

Desde la raíz del proyecto, abrí el intérprete con `python3` y probá las funciones.

```pycon
>>> from calculator import add, subtract, multiply, divide, power, sqrt, modulo
>>> add(7, 3)
10
>>> subtract(7, 3)
4
>>> multiply(7, 3)
21
>>> divide(7, 2)
3.5
>>> power(2, 3)
8.0
>>> sqrt(2.25)
1.5
>>> modulo(7, 3)
1
```

## Uso desde la terminal

Desde la raíz del proyecto, ejecutá `python3 -m calculator_cli` seguido de un subcomando. Los operandos se interpretan como números de punto flotante. Pasá un operando para `sqrt` y dos para `add`, `subtract`, `multiply`, `divide`, `power` y `modulo`.

```bash
python3 -m calculator_cli add 2.5 3
python3 -m calculator_cli subtract 7 3
python3 -m calculator_cli multiply 7 3
python3 -m calculator_cli divide 7 2
python3 -m calculator_cli power 2 3
python3 -m calculator_cli sqrt 2.25
python3 -m calculator_cli modulo 7 3
```

El resultado se imprime en la salida estándar (`stdout`). Por ejemplo, `divide 7 2` imprime `3.5`. Si hay un error de uso o de cálculo, como en `divide 7 0`, el mensaje va a la salida de error estándar (`stderr`) y el proceso termina con un código distinto de cero.

Para consultar la ayuda general o la de un subcomando, usá `--help`.

```bash
python3 -m calculator_cli --help
python3 -m calculator_cli sqrt --help
```

## Ejecutar todas las pruebas

Desde la raíz del proyecto, ejecutá este comando para descubrir y correr todas las pruebas con salida detallada.

```bash
python3 -m unittest -v
```
