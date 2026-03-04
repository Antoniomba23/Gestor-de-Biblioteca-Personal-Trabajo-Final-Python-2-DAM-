# Proyecto Final Python - Grupo IX (Versión Final Sprint 2)

**Alumno:** Antonio MBA NZANG (Grupo IX)
**Proyecto:** Gestor de Biblioteca Personal

## 1. Diseño del Proyecto
El proyecto consiste en una aplicación de consola finalizada para gestionar una colección personal de libros. Permite almacenar la información de forma persistente en un archivo local (`mis_libros.csv`). La aplicación resalta por ser robusta y fácil de utilizar.

## 2. Documentación no técnica
Este programa es un **Gestor de Biblioteca Personal** intuitivo donde todas las opciones están a un número de distancia.

¿Qué puede hacer el programa?
- **Catálogo digital ordenado**: Ver todos los libros registrados, mostrándose además ordenados alfabéticamente por título.
- **Añadir nuevas lecturas**: Registrar libros nuevos mediante un rápido cuestionario.
- **Buscador**: Encontrar libros ingresando una palabra clave del título o el autor.
- **Control de lectura**: Marcar qué libros ya has leído para diferenciarlos.
- **Limpieza**: Borrar libros que ya no quieras tener registrados.
- **Estadísticas (NOVEDAD SPRINT 2)**: Mostrar rápidamente un conteo de tu avance de lectura (libros totales, leídos vs pendientes).

## 3. Diagrama de flujo
```mermaid
graph TD
    A([Inicio: Ejecutar programa]) --> B{¿Existe archivo CSV?}
    B -- Sí --> C[Cargar libros en memoria]
    B -- No --> D[Crear archivo vacío temporal]
    D --> C
    C --> E[Mostrar Menú Principal]
    E --> F{¿Qué opción elige el usuario?}
    F -- Opción 1 --> G[Mostrar lista de libros (Alfabéticamente)]
    F -- Opción 2 --> H[Añadir nuevo libro (Validado)]
    F -- Opción 3 --> I[Buscar libro por título/autor]
    F -- Opción 4 --> J[Marcar libro como leído (Validado)]
    F -- Opción 5 --> K[Borrar libro de la lista (Validado)]
    F -- Opción 6 --> N[Mostrar Estadísticas Generales]
    F -- Opción 7 --> L([Salir del programa])
    
    G --> E
    H --> M[Guardar datos en archivo CSV]
    I --> E
    J --> M
    K --> M
    N --> E
    M --> E
```

## 4. Objetivos y Robustez (Logros del Proyecto)
- Aplicar **Programación Orientada a Objetos** creando y utilizando la clase `Libro`.
- Documentación e inserción de comentarios con técnica **"Docstrings"** aplicada correctamente en ambos módulos.
- Se ha alcanzado un alto nivel de **Robustez Técnica:** Las posibles fallas de usuario (escribir texto en vez de números para fechas u opciones de menú, índices fuera de rango) son capturadas explícitamente usando comandos de excepciones `try - except ValueError`, indicando al usuario instrucciones de corrección legibles sin crashear el motor del proyecto.
- Demostrado **control de versiones constante** vía Git.

## 5. Estructura del proyecto
* **`libro.py`**: Define la clase `Libro` junto con su documentación.
* **`main.py`**: Módulo principal que alberga el ciclo *while* principal, validaciones de *inputs* y la lógica completa.
* **`mis_libros.csv`**: Fichero de texto tipo base de datos para asegurar persistencia.
* **`README.md`**: El presente documento actualizado para la presentación final.
