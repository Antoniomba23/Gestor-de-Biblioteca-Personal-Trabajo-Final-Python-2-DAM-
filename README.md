# Biblioteca Personal (Sprint 1)

Este es un proyecto sencillo de Python para la primera evaluación de Programación. Nuestro objetivo en este **primer sprint** es tener funcionando un sistema en la consola donde podamos guardar nuestros libros y mantener un registro de ellos en un fichero `.csv` usando el método `split(",")` aprendido en clase.

## ¿Qué puede hacer el programa de momento?
- Mostrar una lista numerada con todos los libros.
- Añadir libros a la colección indicando su título, autor, año y género.
- Buscar libros escribiendo una parte de su título o autor.
- Marcar los libros seleccionándolos para indicar que ya se han leído.
- Borrar libros de la biblioteca.

## Estructura del Proyecto
Hemos mantenido todo muy simple para este primer Sprint:

- `libro.py`: Aquí definimos la clase Libro que usaremos para guardar propiedades (titulo, autor, etc.).
- `main.py`: Contiene el menú interactivo con los bucles, y toda la lógica para guardar/leer del archivo `mis_libros.csv`.

## Cómo probarlo
Abre una terminal en esta misma carpeta y ejecuta:

```cmd
python main.py
```
