import os  
import json  
import urllib.request 
import urllib.parse 
from libro import Libro

archivo = "mis_libros.csv"

def cargar_libros():
    """
    Lee los libros desde el archivo CSV.
    Si el archivo no existe, lo crea vacío y devuelve una lista vacía.
    """
    libros = []
    
    if not os.path.exists(archivo):
        f = open(archivo, "w", encoding="utf-8")
        f.close()
        return libros

    try:
        f = open(archivo, "r", encoding="utf-8")
        lineas = f.readlines()
        f.close()

        for linea in lineas:
            linea = linea.strip()
            if linea == "":
                continue
                
            datos = linea.split(",")
            titulo = datos[0]
            autor = datos[1]
            anio = int(datos[2])
            genero = datos[3]
            
            if datos[4] == "True":
                leido = True
            else:
                leido = False
                
            libro = Libro(titulo, autor, anio, genero, leido)
            libros.append(libro)
            
    except Exception as e:
        print("Hubo un error al leer el archivo:", e)
        
    return libros

def guardar_libros(libros):
    """
    Guarda la lista de libros actual sobrescribiendo el archivo CSV.
    """
    try:
        f = open(archivo, "w", encoding="utf-8")
        for libro in libros:
        # Escribimos los datos separados por comas
            linea = libro.titulo + "," + libro.autor + "," + str(libro.anio) + "," + libro.genero + "," + str(libro.leido) + "\n"
            f.write(linea)
        f.close()
    except Exception as e:
        print("Hubo un error al guardar el archivo:", e)

def mostrar_menu():
    """Muestra las opciones del programa en consola."""
    print("\n=== MI BIBLIOTECA ===")
    print("1. Ver libros (Alfabéticamente)")
    print("2. Añadir libro")
    print("3. Buscar libro")
    print("4. Marcar como leído")
    print("5. Borrar libro")
    print("6. Ver estadísticas")
    print("7. Buscar en Internet (API)")
    print("8. Salir")
    print("=====================")

def run():
    """
    Función principal que maneja el bucle del menú y la lógica del usuario.
    Incluye manejo de errores para evitar que el programa falle.
    """
    libros = cargar_libros()
    salir = False
    
    while not salir:
        mostrar_menu()
        opcion = input("Elige una opción: ")
        
        if opcion == "1":
            print("\nTus libros:")
            # Ordenamos la lista alfabéticamente por título antes de mostrarla
            libros.sort(key=lambda x: x.titulo.lower())
            
            for i in range(len(libros)):
                print("[" + str(i+1) + "] " + str(libros[i]))
                
        elif opcion == "2":
            titulo = input("Título: ").strip()
            if titulo == "":
                print("El título no puede estar vacío.")
                continue
                
            # Comprobar si ya existe el libro para no repetir datos
            existe = False
            for libro in libros:
                if libro.titulo.lower() == titulo.lower():
                    existe = True
                    break
            
            if existe:
                print("¡Ese libro ya está en tu biblioteca! No se ha añadido.")
                continue
                
            autor = input("Autor: ").strip()
            
            # Control de error: Validar que el año es un número
            try:
                anio = int(input("Año: "))
            except ValueError:
                print("Error: Tienes que introducir un número entero para el año.")
                continue
                
            genero = input("Género: ").strip()
            
            nuevo_libro = Libro(titulo, autor, anio, genero)
            libros.append(nuevo_libro)
            guardar_libros(libros)
            print("Libro guardado correctamente.")
            
        elif opcion == "3":
            busqueda = input("Qué libro o autor buscas? ").lower()
            encontrados = False
            for libro in libros:
                if busqueda in libro.titulo.lower() or busqueda in libro.autor.lower():
                    print("- " + str(libro))
                    encontrados = True
            
            if not encontrados:
                print("No se encontró ningún libro con ese nombre o autor.")
                    
        elif opcion == "4":
            for i in range(len(libros)):
                print("[" + str(i+1) + "] " + str(libros[i]))
                
            # Control de error: Validar el número introducido
            try:
                num = int(input("Número del libro que has leído: "))
                if num < 1 or num > len(libros):
                    print("Ese número de libro no existe en la lista.")
                else:
                    libros[num-1].leido = True 
                    guardar_libros(libros)
                    print("Marcado como leído.")
            except ValueError:
                print("Error: Tienes que introducir un número válido.")
            
        elif opcion == "5":
            for i in range(len(libros)):
                print("[" + str(i+1) + "] " + str(libros[i]))
            
            # Control de error: Validar el número introducido
            try:
                num = int(input("Número de libro a borrar: "))
                if num < 1 or num > len(libros):
                    print("Ese número de libro no existe en la lista.")
                else:
                    borrado = libros.pop(num-1)
                    guardar_libros(libros)
                    print("Se ha borrado: " + borrado.titulo)
            except ValueError:
                print("Error: Tienes que introducir un número válido.")
                
        elif opcion == "6":
            # Extra funcional: Ver Estadísticas
            total = len(libros)
            leidos = 0
            
            for libro in libros:
                if libro.leido == True:
                    leidos += 1
            
            pendientes = total - leidos
            
            print("\n--- ESTADÍSTICAS ---")
            print("Total de libros:", total)
            print("Libros leídos:", leidos)
            print("Libros pendientes:", pendientes)
            print("--------------------")
            
        elif opcion == "7":
            # Extra API: Buscar libro online para cubrir la Unidad 5
            busqueda = input("Dime el título del libro para buscar en Internet: ").strip()
            if busqueda == "":
                print("El título no puede estar vacío.")
                continue
            
            print("Buscando en OpenLibrary... (espera unos segundos)")
            try:
                # Preparamos la URL (cambiando espacios a formato de web)
                url = "https://openlibrary.org/search.json?q=" + urllib.parse.quote(busqueda) + "&limit=1"
                
                # Hacemos la petición HTTP a la API
                respuesta = urllib.request.urlopen(url)
                
                # Transformamos la respuesta en texto JSON a Diccionarios de Python
                datos = json.loads(respuesta.read())
                
                if datos["numFound"] > 0:
                    libro_api = datos["docs"][0]
                    titulo_api = libro_api.get("title", "Desconocido")
                    autor_api = libro_api.get("author_name", ["Desconocido"])[0]
                    anio_api = libro_api.get("first_publish_year", "Desconocido")
                    
                    print("\n--- RESULTADO DE INTERNET ---")
                    print("Título original:", titulo_api)
                    print("Autor principal:", autor_api)
                    print("Año de publicación:", anio_api)
                    print("-----------------------------")
                    
                    # Alumno pide: Agregar la opción de guardarlo al CSV
                    guardar = input("\n¿Quieres añadir este libro a tu biblioteca? (s/n): ").strip().lower()
                    if guardar == "s":
                        # Comprobar si ya existe el libro de la API para no repetir
                        existe = False
                        for libro in libros:
                            # Ignoramos mayúsculas para comparar
                            if libro.titulo.lower() == titulo_api.lower():
                                existe = True
                                break
                                
                        if existe:
                            print("¡Ese libro ya está en tu biblioteca! No ha sido añadido.")
                            continue
                            
                        genero = input("Añade un género literario para guardarlo: ").strip()
                        
                        # Nos aseguramos de que el año viene en número para que no falle nuestro class Libro
                        try:
                            anio_num = int(anio_api)
                        except ValueError:
                            anio_num = 0  # Si la API no lo tiene, ponemos 0
                            
                        nuevo_libro_api = Libro(titulo_api, autor_api, anio_num, genero, False)
                        libros.append(nuevo_libro_api)
                        guardar_libros(libros)
                        print("¡Libro descargado de Internet y guardado exitosamente!")
                        
                else:
                    print("No he encontrado nada en Internet con ese nombre.")
                    
            except Exception as e:
                print("Error de conexión con la API:", e)
                
        elif opcion == "8":
            print("Adiós!")
            salir = True
            
        else:
            print("Opción incorrecta.")

if __name__ == "__main__":
    run()
