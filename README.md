# Proyecto Final Python - Grupo IX

**Alumno:** Antonio MBA NZANG (Grupo IX)
**Proyecto:** Gestor de Biblioteca Personal

## 1. Diseño del Proyecto
El proyecto consiste en una aplicación de consola para gestionar una colección personal de libros. Permite almacenar la información de los libros leídos o pendientes de leer de forma persistente en un archivo local (`mis_libros.csv`). La aplicación es interactiva, mostrando un menú que guía al usuario de manera sencilla.

## 2. Documentación no técnica
Este programa es un **Gestor de Biblioteca Personal** muy fácil e intuitivo. Sirve para que cualquier persona pueda llevar un registro ordenado de los libros que tiene, sin necesidad de tener programas complejos instalados. Todo se gestiona escribiendo números en la consola.

¿Qué puede hacer el programa?
- **Catálogo digital**: Ver todos los libros registrados con sus datos principales.
- **Añadir nuevas lecturas**: Registrar libros nuevos en el sistema.
- **Buscador**: Encontrar libros rápidamente ingresando una palabra clave del título o del creador.
- **Control de lectura**: Seleccionar y marcar qué libros ya has leído para diferenciarlos de los pendientes.
- **Limpieza**: Borrar libros que ya no quieras tener registrados.

## 3. Diagrama de flujo
```mermaid
graph TD
    A([Inicio: Ejecutar programa]) --> B{¿Existe archivo CSV?}
    B -- Sí --> C[Cargar libros en memoria]
    B -- No --> D[Crear archivo vacío temporal]
    D --> C
    C --> E[Mostrar Menú Principal]
    E --> F{¿Qué opción elige el usuario?}
    F -- Opción 1 --> G[Mostrar lista de libros]
    F -- Opción 2 --> H[Añadir nuevo libro]
    F -- Opción 3 --> I[Buscar libro por título/autor]
    F -- Opción 4 --> J[Marcar libro como leído]
    F -- Opción 5 --> K[Borrar libro de la lista]
    F -- Opción 6 --> L([Salir del programa])
    
    G --> E
    H --> M[Guardar datos en archivo CSV]
    I --> E
    J --> M
    K --> M
    M --> E
```

## 4. Objetivos que se quieren conseguir
- Consolidar los conceptos base de **Python** (uso de listas, bucles `while`/`for`, y sentencias condicionales `if`/`elif`).
- Aplicar **Programación Orientada a Objetos** creando y utilizando la clase `Libro`.
- Conseguir la **persistencia de datos** leyendo y escribiendo en ficheros de texto (CSV) directamente empleando las funciones `open()` y métodos como `.split(",")`.
- Crear una **experiencia de usuario fluida** por consola, que no dependa de bases de datos complejas para su primer sprint.

## 5. Estructura del proyecto
Para este **Sprint 1** presentamos la funcionalidad principal ya comenzada, contenida en los siguientes archivos:

* **`libro.py`**: Define la clase `Libro`, encargada de estructurar cómo se guarda cada título.
* **`main.py`**: Módulo principal que contiene la lógica completa (carga y guardado de archivos, mostrar el menú, y reaccionar a las opciones del usuario).
* **`mis_libros.csv`**: Fichero de texto donde se acumulan los datos a modo de base de datos casera.
* **`README.md`**: El presente documento explicativo para la entrega.
