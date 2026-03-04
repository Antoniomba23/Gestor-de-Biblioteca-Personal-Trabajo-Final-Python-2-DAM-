import os
from libro import Libro

archivo = "mis_libros.csv"

def cargar_libros():
    libros = []
    # Si el archivo no existe, lo creamos vacío y devolvemos la lista vacía
    if not os.path.exists(archivo):
        f = open(archivo, "w", encoding="utf-8")
        f.close()
        return libros

    f = open(archivo, "r", encoding="utf-8")
    lineas = f.readlines()
    f.close()

    for linea in lineas:
        # Quitamos el salto de línea del final
        linea = linea.strip()
        if linea == "":
            continue
            
        # Separamos los datos usando la coma
        datos = linea.split(",")
        
        # En el CSV tenemos: titulo, autor, anio, genero, leido
        titulo = datos[0]
        autor = datos[1]
        anio = int(datos[2])
        genero = datos[3]
        
        # Convertimos el string a boolean
        if datos[4] == "True":
            leido = True
        else:
            leido = False
            
        # Creamos el libro y lo añadimos a la lista
        libro = Libro(titulo, autor, anio, genero, leido)
        libros.append(libro)
        
    return libros

def guardar_libros(libros):
    f = open(archivo, "w", encoding="utf-8")
    for libro in libros:
        # Escribimos los datos separados por comas
        linea = libro.titulo + "," + libro.autor + "," + str(libro.anio) + "," + libro.genero + "," + str(libro.leido) + "\n"
        f.write(linea)
    f.close()

def mostrar_menu():
    print("\n=== MI BIBLIOTECA ===")
    print("1. Ver libros")
    print("2. Añadir libro")
    print("3. Buscar libro")
    print("4. Marcar como leído")
    print("5. Borrar libro")
    print("6. Salir")
    print("=====================")

def run():
    libros = cargar_libros()
    
    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ")
        
        if opcion == "1":
            print("\nTus libros:")
            for i in range(len(libros)):
                print("[" + str(i+1) + "] " + str(libros[i]))
                
        elif opcion == "2":
            titulo = input("Título: ")
            autor = input("Autor: ")
            anio = int(input("Año: "))
            genero = input("Género: ")
            
            nuevo_libro = Libro(titulo, autor, anio, genero)
            libros.append(nuevo_libro)
            guardar_libros(libros)
            print("Libro guardado.")
            
        elif opcion == "3":
            busqueda = input("Qué libro o autor buscas? ").lower()
            for libro in libros:
                if busqueda in libro.titulo.lower() or busqueda in libro.autor.lower():
                    print("- " + str(libro))
                    
        elif opcion == "4":
            for i in range(len(libros)):
                print("[" + str(i+1) + "] " + str(libros[i]))
            num = int(input("Número del libro que has leído: "))
            # Restamos 1 porque el array empieza en 0
            libros[num-1].leido = True 
            guardar_libros(libros)
            print("Marcado como leído.")
            
        elif opcion == "5":
            for i in range(len(libros)):
                print("[" + str(i+1) + "] " + str(libros[i]))
            num = int(input("Número de libro a borrar: "))
            borrado = libros.pop(num-1)
            guardar_libros(libros)
            print("Se ha borrado: " + borrado.titulo)
            
        elif opcion == "6":
            print("Adiós!")
            break
            
        else:
            print("Opción incorrecta.")

if __name__ == "__main__":
    run()
