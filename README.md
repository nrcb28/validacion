# Validador JSON local

Comprueba uno o varios documentos UTF-8 con Python 3.9 o posterior. Detecta errores de sintaxis, claves duplicadas incluso dentro de objetos anidados y constantes como NaN o Infinity. Acepta una marca BOM inicial.

```sh
python validar.py ejemplo.json
python -m unittest -v
```

Añade más rutas separadas por espacios para revisar varios archivos. El programa imprime las rutas y el diagnóstico sin volcar los datos. Devuelve 0 si todos pasan, 1 si alguno falla y 2 si faltan argumentos. Comprueba la sintaxis y la unicidad de claves. Las reglas de negocio y los esquemas quedan fuera de esta comprobación.
