# Diseño básico del algoritmo

## Pseudocódigo
1) Definir variables
actual_label = None
actual_sequence = ""

2) Abrir archivo FASTA
Usar un ciclo for para poder leer cada línea
    a) Eliminar espacios y saltos de línea
    c) Si la línea comienza con ">":
        - si actual_label no es None, se ejecuta un análisis de la secuencia anterior
        - guardar la nueva etiqueta
        - reiniciar actual_sequence
    d) Si no:
        - convertir toda la secuencia a mayúsculas
        - concatenar a actual_sequence

3) Al terminar el ciclo for, analizar la última secuencia
    

## Código mermaid (diagrama de flujo)

```mermaid
graph TD
    A[Inicio: Abrir y leer archivo línea por línea] --> B{¿La línea empieza con '>'?}
    
    B -- Sí --> C{¿Ya había una secuencia antes?}
    C -- Sí --> D[Analizar secuencia anterior e imprimir]
    C -- No --> E[Guardar nueva Etiqueta]
    D --> E
    E --> F[Reiniciar actual_sequence]
    
    B -- No --> G[Limpiar texto y pasar a MAYÚSCULAS]
    G --> H[Pegar/Concatenar letras a actual_sequence]
    
    F --> I[Siguiente línea]
    H --> I
    I --> B