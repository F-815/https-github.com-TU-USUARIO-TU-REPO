# Trabajo con Archivos de Texto en Python
# Autor: Franklin Tapuy
# Descripción: Escritura y lectura de un archivo de texto en Python

# -------------------------------
# Escritura de Archivo de Texto
# -------------------------------
# Creamos un archivo llamado "my_notes.txt" y escribimos tres notas personales
archivo = open("my_notes.txt", "w")  # "w" = write (escribir)
archivo.write("Nota 1: Hoy estoy aprendiendo Python.\n")
archivo.write("Nota 2: Los archivos de texto son muy útiles.\n")
archivo.write("Nota 3: Estoy practicando lectura y escritura de archivos.\n")
archivo.close()  # Siempre cerrar el archivo después de escribir

# -------------------------------
# Lectura de Archivo de Texto
# -------------------------------
# Abrimos el archivo en modo lectura "r" y mostramos el contenido
archivo = open("my_notes.txt", "r")  # "r" = read (leer)

print("Contenido del archivo:\n")
for linea in archivo:
    print(linea.strip())  # .strip() quita los saltos de línea

archivo.close()  # Siempre cerrar el archivo después de leer
