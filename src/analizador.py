# Primero definimos el analizador y variables
def analizador(label, sequence):
    if len(sequence) == 0: # Validar si la secuencia está vacía
        print(f"Análisis de: {label}")
        print("Error: La secuencia está vacía.")
        return
    accepted_nucleotides = {'A', 'C', 'G', 'T', 'U'} # Validar caracteres
    valid = True

    for nucleotide in sequence:
        if nucleotide not in accepted_nucleotides:
            valid = False
            break # Si se encuentra un carácter no válido, se detiene el proceso
    if not valid:
        print(f"Análisis de: {label}")
        print("Error: La secuencia contiene caracteres no válidos.")
        return

    length = len(sequence) # Se calcula la longitud de la secuencia

    print(f"Análisis de: {label}")
    print(f"Longitud de la secuencia: {length}")
    print(f"Porcentaje de cada nucleótido:")

    for nucleotide in accepted_nucleotides: # Se calcula el porcentaje de cada nucleótido
        count = sequence.count(nucleotide)
        percentage = (count / length) * 100
        print(f"{nucleotide}: {percentage:.2f}%")


# Ahora cremos la función principal para ejecutar el programa
FASTA = "data/ejemplo.fasta"

actual_label = None
actual_sequence = ""

with open(FASTA, 'r') as file:
    for line in file: # Ciclo for para leer de línea en línea
        line = line.strip() # Se eliminan los espacios al inicio y al final
        if not line:
            continue
        if line.startswith('>'): # Se lee si la línea es una etiqueta
            if actual_label is not None:
                analizador(actual_label, actual_sequence)
            actual_label = line[1:]  # Elimina el '>'
            actual_sequence = ""
        else:
            actual_sequence += line.upper()

    if actual_label is not None:
        analizador(actual_label, actual_sequence)
