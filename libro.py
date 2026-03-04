"""
Módulo libro.py
Define la clase Libro que usaremos para nuestro Gestor de Biblioteca.
"""

class Libro:
    """Representa un libro individual de la biblioteca."""
    
    def __init__(self, titulo, autor, anio, genero, leido=False):
        """
        Constructor de la clase Libro.
        Asigna el título, autor, año de publicación, género y si está leído.
        """
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.genero = genero
        self.leido = leido 

    def __str__(self):
        """
        Muestra la información del libro formateada cuando se imprime por pantalla.
        """
        if self.leido:
            estado = "Leído"
        else:
            estado = "Pendiente"
            
        return self.titulo + " - " + self.autor + " (" + str(self.anio) + ") [" + estado + "]"
