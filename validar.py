"""Comprueba documentos JSON locales sin imprimir su contenido."""
import argparse
import json
from pathlib import Path
import sys


def objeto(pares):
    resultado = {}
    for clave, valor in pares:
        if clave in resultado:
            raise ValueError("clave duplicada")
        resultado[clave] = valor
    return resultado


def constante_invalida(_):
    raise ValueError("constante numérica no válida")


def validar(texto):
    json.loads(texto, object_pairs_hook=objeto, parse_constant=constante_invalida,
               parse_int=str, parse_float=str)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivos", type=Path, nargs="+")
    estado = 0
    for archivo in parser.parse_args().archivos:
        try:
            validar(archivo.read_text(encoding="utf-8-sig"))
        except json.JSONDecodeError as error:
            motivo = f"error de sintaxis en línea {error.lineno}, columna {error.colno}"
        except (OSError, UnicodeError):
            motivo = "archivo inaccesible o codificación incorrecta"
        except RecursionError:
            motivo = "demasiados niveles de anidación"
        except ValueError as error:
            motivo = str(error)
        else:
            print(f"{archivo} OK")
            continue
        print(f"{archivo} — {motivo}", file=sys.stderr)
        estado = 1
    return estado


if __name__ == "__main__":
    sys.exit(main())
