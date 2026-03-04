# Proyecto Final Python - Grupo IX (Versión Final Sprint 2)

**Alumno:** Antonio MBA NZANG (Grupo IX)
**Proyecto:** Gestor de Biblioteca Personal

## 1. Diseño del Proyecto
El proyecto consiste en una aplicación de consola finalizada para gestionar una colección personal de libros. Permite almacenar la información de forma persistente en un archivo local (`mis_libros.csv`). La aplicación resalta por ser robusta, fácil de utilizar e incluye conectividad en tiempo real (consultas JSON) para resolver la Unidad 5 de la evaluación.

## 2. Documentación no técnica
Este programa es un **Gestor de Biblioteca Personal** intuitivo donde todas las opciones están a un número de distancia.

¿Qué puede hacer el programa?
- **Catálogo digital ordenado**: Ver todos los libros registrados, mostrándose además ordenados alfabéticamente por título.
- **Añadir nuevas lecturas**: Registrar libros nuevos mediante un rápido cuestionario local.
- **Buscador**: Encontrar libros ingresando una palabra clave del título o el autor en la base de datos propia.
- **Control de lectura**: Marcar qué libros ya has leído para diferenciarlos.
- **Limpieza**: Borrar libros que ya no quieras tener registrados.
- **Estadísticas (NOVEDAD SPRINT 2)**: Mostrar rápidamente un conteo de tu avance de lectura (libros totales, leídos vs pendientes).
- **Consultas a Internet (API - NOVEDAD UNIDAD 5)**: Interroga a la inmensa OpenLibrary y extrae (descarga) de forma automática los datos originales del libro (Autor, Título, Año) permitiendo añadirlo instantáneamente al fichero CSV, con confirmación "(s/n)".

## 3. Diagrama de flujo actualizado
```mermaid
graph TD
    A([Inicio: Ejecutar programa]) --> B{¿Existe archivo CSV?}
    B -- Sí --> C[Cargar libros en memoria]
    B -- No --> D[Crear archivo vacío temporal]
    D --> C
    C --> E[Mostrar Menú Principal]
    E --> F{¿Qué opción elige el usuario?}
    F -- Opción 1 --> G[Mostrar lista de libros (Alfabéticamente)]
    F -- Opción 2 --> H[Añadir libro manualmente (Validado)]
    F -- Opción 3 --> I[Buscar libro local]
    F -- Opción 4 --> J[Marcar libro como leído]
    F -- Opción 5 --> K[Borrar libro]
    F -- Opción 6 --> N[Mostrar Estadísticas]
    F -- Opción 7 --> O[Buscar en API (OpenLibrary)]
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

## 4. Objetivos y Robustez (Logros del Proyecto)
- Aplicar **Programación Orientada a Objetos** creando y utilizando la clase `Libro`.
- Documentación e inserción de comentarios con técnica **"Docstrings"** aplicada correctamente en ambos módulos.
- Se ha alcanzado un alto nivel de **Robustez Técnica:** Las posibles fallas de usuario son capturadas explícitamente usando comandos de excepciones `try - except ValueError / Exception`, indicando al usuario instrucciones legibles sin crashear el motor del proyecto.
- **Integración con Servicios Web:** Se utiliza la librería nativa `urllib.request` y el paquete `json` de manipulación de texto estructurado para comunicarse con una API externa (Unidad 5). Todo resuelto dinámicamente.
- Demostrado **control de versiones constante** vía Git.

## 5. Estructura del proyecto
* **`libro.py`**: Define la clase `Libro` junto con su documentación.
* **`main.py`**: Módulo principal que alberga el ciclo *while* principal, validaciones de *inputs*, conexiones a Internet y la lógica completa.
* **`mis_libros.csv`**: Fichero de texto tipo base de datos para asegurar persistencia.
* **`README.md`**: El presente documento actualizado para la presentación final.
