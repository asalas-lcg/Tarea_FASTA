# Analizador de secuencias FASTA

Un FASTA es un archivo de texto científico que cumple con dos características principales
1) La etiqueta empieza con un símbolo ">"
2) Las siguientes líneas después del > y antes del siguiente > son atribuidas al > 

Los archivos FASTA son comunmente utilizados para almacenar secuencias del genoma; sin embargo, por sí solos no contienen un análisis de cada secuencia.

Para poder analizar un archivo FASTA, tenemos los siguientes requisitos:
1) El programa debe de leer un archivo FASTA de una carpeta dada
2) El programa debe de identificar cada etiqueta con su secuencia correspondiente
3) El programa debe de dar un análisis de cada secuencia, incluyendo:
    a) La longitud de la secuencia
    b) El porcentaje de cada base (A, T, C, G, U)
    c) Validar la secuencia (asegurar que no contenga caracteres diferentes a A, T, C, G, U)
4) El programa no debe fallar si el archivo contiene secuencias vacias o caracteres en minúsculas
5) El programa debe de mostrar un mensaje de error si el archivo no cumple con el formato FASTA
6) El programa debe eliminar saltos de línea entre la secuencia
7) El programa debe imprimir a pantalla el análisis de cad secuencia

Este proyecto busca crear un analizador de secuencias FASTA, que incluya la letra de Uracilo.

