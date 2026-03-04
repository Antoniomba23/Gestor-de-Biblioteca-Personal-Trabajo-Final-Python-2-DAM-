# Proyecto Final Python - Grupo IX (Versión Final Sprint 2)

**Alumno:** Antonio MBA NZANG (Grupo IX)
**Proyecto:** Gestor de Biblioteca Personal

## 1. Diseño del Proyecto
El proyecto consiste en una aplicación de consola finalizada para gestionar una colección personal de libros. Permite almacenar la información de forma persistente en un archivo local (`mis_libros.csv`). La aplicación resalta por ser robusta, fácil de utilizar e incluye conectividad en tiempo real (consultas JSON)

## 2. Documentación no técnica
Este programa es un **Gestor de Biblioteca Personal** intuitivo donde todas las opciones están a un número de distancia.

¿Qué puede hacer el programa?
- **Catálogo digital ordenado**: Ver todos los libros registrados, mostrándose además ordenados alfabéticamente por título.
- **Añadir nuevas lecturas**: Registrar libros nuevos mediante un rápido cuestionario local.
- **Buscador**: Encontrar libros ingresando una palabra clave del título o el autor en la base de datos propia.
- **Control de lectura**: Marcar qué libros ya has leído para diferenciarlos.
- **Limpieza**: Borrar libros que ya no quieras tener registrados.
- **Estadísticas**: Mostrar rápidamente un conteo de tu avance de lectura (libros totales, leídos vs pendientes).
- **Consultas a Internet**: Interroga a la inmensa OpenLibrary y extrae (descarga) de forma automática los datos originales del libro (Autor, Título, Año) permitiendo añadirlo instantáneamente al fichero CSV, con confirmación "(s/n)".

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
    F -- Opción 2 --> H["Añadir libro manualmente (Validado)"]
    F -- Opción 3 --> I[Buscar libro local]
    F -- Opción 4 --> J[Marcar libro como leído]
    F -- Opción 5 --> K[Borrar libro]
    F -- Opción 6 --> N[Mostrar Estadísticas]
    F -- Opción 7 --> O["Buscar en API (OpenLibrary)"]
    F -- Opción 8 --> L([Salir del programa])
    
    G --> E
    H --> M[Guardar datos en archivo CSV]
    I --> E
    J --> M
    K --> M
    N --> E
    
    O --> P{¿Añadir el resultado a la librería?}
    P -- No --> E
    P -- Sí --> M
    
    M --> E
```


## 5. Estructura del proyecto
* **`libro.py`**: Define la clase `Libro` junto con su documentación.
* **`main.py`**: Módulo principal que alberga el ciclo *while* principal, validaciones de *inputs*, conexiones a Internet y la lógica completa.
* **`mis_libros.csv`**: Fichero de texto tipo base de datos para asegurar persistencia.
* **`README.md`**: El presente documento actualizado para la presentación final.
