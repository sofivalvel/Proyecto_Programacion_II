import random

class Compra:
    def __init__(self, usuario, funcion, asientos, precio_total):
        self.__usuario      = usuario
        self.__funcion      = funcion
        self.__asientos     = asientos       
        self.__precio_total = precio_total
        self.__codigo       = self._generar_codigo()


    def _generar_codigo(self):
        """
        Genera un código aleatorio único para identificar la compra.
        Formato: 'CIN-' seguido de un número de 5 dígitos.
        """
        numero = random.randint(10000, 99999)
        codigo = "CIN-" + str(numero)
        return codigo

    def get_codigo(self):
        """Retorna el código único de la compra (ej: 'CIN-47392')."""
        return self.__codigo
    

    def mostrar_ticket(self):
        """
        Imprime en consola el ticket de compra con todos los detalles:
        datos del cliente, información de la función, asientos, precio
        y código de compra con simulación de código de barras.
        """

        f = self.__funcion
        sala = f.get_sala()

        asientos_str = " ".join(self.__asientos)
        if self.__usuario.get_membresia():
            membresia = "Sí"
        else:
            membresia = "No"

        print("\n  ╔══════════════════════════════════════╗")
        print("  ║                CINEX                 ║")
        print("  ╠══════════════════════════════════════╣")

        print("  ║ DATOS DEL CLIENTE                    ║")
        print(f"  ║ Cliente:   {self.__usuario.get_nombre():<26}║")
        print(f"  ║ ID:        {self.__usuario.get_id_usuario():<26}║")

        print("  ╠══════════════════════════════════════╣")

        print("  ║ FUNCIÓN                              ║")
        print(f"  ║ Película:  {f.get_titulo():<26}║")
        print(f"  ║ Tipo:      {f.get_tipo_funcion():<26}║")
        print(f"  ║ Día/Hora:  {f.get_dia_funcion():<26}║")
        print(f"  ║ Sala:      {sala.get_numero_sala():<26}║")
        print(f"  ║ Asientos:  {asientos_str:<26}║")

        print("  ╠══════════════════════════════════════╣")

        print("  ║ PAGO                                 ║")
        print(f"  ║ Total:     ${self.__precio_total:<25}║")
        print(f"  ║ Membresía: {membresia:<26}║")

        print("  ╠══════════════════════════════════════╣")

        print("  ║          CÓDIGO DE COMPRA            ║")
        print(f"  ║ {self.__codigo:^36} ║")
        print("  ║ ||| || ||||| || ||| ||||| ||| ||     ║")
        print("  ║ || ||||| || ||||| || ||||| || |||    ║")

        print("  ╚══════════════════════════════════════╝")
