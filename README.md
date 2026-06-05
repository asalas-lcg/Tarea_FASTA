# Analizador de un archivo FASTA

El presente proyecto busca agilizar el proceso de anallizar u archivo FASTA, dando una validación de nucleótidos, longitud de la secuencia y porcentaje de cada nucleótido.

## Contenidos
- data
    - ejemplo.fasta (ejemplo con uracilo y sin uracilo)
- docs
    - diseño.md (pseudocódigo + código mermaid)
    - requisitos.md (planteamiento del problema + requisitos y limitaciones)
- src
    - analizador.py (código en python)
- README.md

## Beneficios del programa
- Lectura de un archivo FASTA, diferenciando etiquetas de líneas
- Uso de ciclo for para leer cada línea del archivo
- Eliminación de líneas vacias
- Proyección de error al encontrar caracteres no válidos
- Proyección de la longitud de cada secuencia
- Proyección de porcentajes de cada nucleótido