from utilidades import eliminar_tildes

class Funcion:
    def __init__(self, titulo, duracion, genero, año, tipo_funcion, dia_funcion, hora_funcion, sala):
        self.__titulo = titulo
        self.__duracion = duracion
        self.__genero = genero
        self.__año = año
        self.__tipo_funcion = tipo_funcion
        self.__dia_funcion  = dia_funcion
        self.__hora_funcion = hora_funcion
        self.__sala = sala

    def get_titulo(self):       
        return self.__titulo
    
    def get_duracion(self):     
        return self.__duracion
    
    def get_genero(self):       
        return self.__genero
    
    def get_año(self):          
        return self.__año
    
    def get_tipo_funcion(self): 
        return self.__tipo_funcion
    
    def get_dia_funcion(self):  
        return self.__dia_funcion
    
    def get_hora_funcion(self): 
        return self.__hora_funcion
    
    def get_sala(self):         
        return self.__sala
    
    def esta_llena(self):
        """Indica si la sala de esta función ya no tiene asientos disponibles."""

        return self.__sala.esta_llena() 

    def ocupar_asientos(self, codigos):
        """
        Registra los asientos como ocupados en la sala al confirmar una compra.

        Args:
            codigos: lista de códigos de asientos (ej: ["A1", "B3"])
        """
        self.__sala.ocupar_asientos(codigos) 

    def esta_ocupado(self, cod):

        """
        Verifica si un asiento específico ya fue vendido en esta función.

        Args:
            cod: código del asiento a consultar
        Returns:
            True si está ocupado, False si está disponible
        """
        return self.__sala.esta_ocupado(cod)

    def buscar_funciones(funciones, titulo_sintildes):

        """
        Busca en la cartelera todas las funciones que coincidan con un título.
        Compara sin tildes para evitar problemas de escritura del usuario.

        Args:
            funciones: lista completa de objetos Funcion
            titulo_sintildes: título ingresado por el usuario ya sin tildes
        Returns:
            lista de funciones que coinciden con el título
        """
        resultado = []

        for f in funciones:
            titulo = eliminar_tildes(f.get_titulo())
            if titulo == titulo_sintildes:
                resultado.append(f)

        return resultado
    
