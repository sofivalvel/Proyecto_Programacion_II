class Usuario:
    def __init__(self, id_usuario, nombre_apellido, tiene_membresia):
        self.__id_usuario = id_usuario
        self.__nombre = nombre_apellido
        self.__membresia = tiene_membresia
        self.__historial_compras = []

    def get_id_usuario(self):               
        return self.__id_usuario
    
    def get_nombre(self):           
        return self.__nombre
    
    def get_membresia(self):        
        return self.__membresia

    def activar_membresia(self):
        """Activa la membresía VIP del usuario para aplicar descuentos."""
        self.__membresia = True

    def agregar_compra(self, compra):
        """
        Guarda una compra en el historial del usuario.

        Args:
            compra: objeto Compra a registrar
        """
        self.__historial_compras.append(compra)

    def get_historial_compras(self):
        """Retorna la lista de todas las compras realizadas por el usuario."""

        return self.__historial_compras