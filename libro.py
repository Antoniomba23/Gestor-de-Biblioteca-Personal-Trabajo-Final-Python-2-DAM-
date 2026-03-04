class Libro:
    # Constructor de la clase Libro
    def __init__(self, titulo, autor, anio, genero, leido=False):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self.genero = genero
        self.leido = leido 

    # Para mostrar el libro por pantalla fácilmente
    def __str__(self):
        if self.leido:
            estado = "Leído"
        else:
            estado = "Pendiente"
            
        return self.titulo + " - " + self.autor + " (" + str(self.anio) + ") [" + estado + "]"
