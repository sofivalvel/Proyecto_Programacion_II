class Sala:
    def __init__(self, numero_sala):
        self.__numero_sala = numero_sala
        self.__ocupados = []
        self.__asientos_normal = [
            ["A1","A2","A3","A4","A5","A6","A7"],
            ["B1","B2","B3","B4","B5","B6","B7"],
            ["C1","C2","C3","C4","C5","C6","C7"],
            ["D1","D2","D3","D4","D5","D6","D7"],
        ]
        self.__asientos_vip = [
            ["E1","E2", "E3","E4","E5","E6"],
            ["F1","F2","F3","F4","F5","F6"],
        ]

    def get_numero_sala(self):
        """Retorna el número identificador de la sala."""
        return self.__numero_sala

    def get_ocupados(self):
        """Retorna la lista de códigos de asientos actualmente ocupados."""
        return self.__ocupados

    def obtener_categoria(self, cod_asiento):

        """
        Determina si un asiento es normal o VIP según su código.

        Args:
            cod_asiento: código del asiento (ej: 'A1', 'E3')
        Returns:
            'normal', 'vip', o None si el asiento no existe
        """
        for fila in self.__asientos_normal:
            if cod_asiento in fila:
                return "normal"
        for fila in self.__asientos_vip:
            if cod_asiento in fila:
                return "vip"
        return None

    def asiento_existe(self, cod_asiento):
        """
        Verifica si un código de asiento es válido en esta sala.

        Args:
            cod_asiento: código a verificar (ej: 'B4')
        Returns:
            True si existe, False si no
        """

        return self.obtener_categoria(cod_asiento) is not None

    def esta_ocupado(self, cod_asiento):
        """
        Verifica si un asiento específico ya fue vendido.

        Args:
            cod_asiento: código del asiento a verificar
        Returns:
            True si está ocupado, False si está disponible
        """

        return cod_asiento in self.__ocupados

    def ocupar_asientos(self, lista_codigos):
        """
        Marca una lista de asientos como ocupados al confirmar una compra.

        Args:
            lista_codigos: lista de códigos a ocupar (ej: ["A1", "A2"])
        """

        for cod in lista_codigos:
            self.__ocupados.append(cod)
    
    def esta_llena(self):
        """
        Indica si la sala alcanzó su capacidad máxima (40 asientos ocupados).

        Returns:
            True si está llena, False si aún hay disponibilidad
        """

        return len(self.__ocupados) >= 40

    def mostrar_tablero(self):

        """
        Imprime en consola el mapa visual de la sala con colores:
        - Verde: asiento disponible
        - Rojo: asiento ocupado
        Muestra primero los asientos normales y luego los VIP.
        """

        VERDE = "\033[42m\033[30m"
        ROJO  = "\033[41m\033[97m"
        RESET = "\033[0m"

        print("\n         ══════ PANTALLA ══════\n")
        print("  ══════════ ASIENTOS NORMALES ══════════\n")

        for fila in self.__asientos_normal:
            print("  ", end="")

            for asiento in fila:

                if asiento in self.__ocupados:
                    color = ROJO
                else:
                    color = VERDE

                print(color, end="")
                print("|", end="")
                print(asiento, end="")
                print("|", end="")
                print(RESET, end="  ")

            print()

        print("\n  ════════════ ASIENTOS VIP ═════════════\n")

        for fila in self.__asientos_vip:
            print("      ", end="")

            for asiento in fila:

                if asiento in self.__ocupados:
                    color = ROJO
                else:
                    color = VERDE

                print(color, end="")
                print("|", end="")
                print(asiento, end="")
                print("|", end="")
                print(RESET, end="  ")

            print()

        print("\n  ═══════════════════════════════════════\n")


class Sala2D(Sala):

    """
    Crea una sala de cine con tecnología 2D.
    Precio base: $12.000.
    """

    def __init__(self, numero_sala):
        super().__init__(numero_sala)
        self.__precio_base = 12000

    def get_precio_base(self):
        """Retorna el precio base de una boleta 2D ($12.000)."""

        return self.__precio_base

    def calcular_precio_total(self, categoria, tiene_membresia):

        """
        Calcula el precio final de un asiento según su categoría
        y si el usuario tiene membresía VIP.

        - Asiento VIP: +$6.000 al precio base
        - Membresía VIP: 15% de descuento sobre el total

        Args:
            categoria: 'normal' o 'vip'
            tiene_membresia: True si el usuario tiene membresía activa
        Returns:
            Precio final como entero
        """
                
        precio = self.__precio_base
        if categoria == "vip":
            precio += 6000
        if tiene_membresia:
            precio = precio * 0.85
        return int(precio)


class Sala3D(Sala):

    """
    Crea una sala de cine con tecnología 3D.
    Precio base: $15.000.
    """

    def __init__(self, numero_sala):
        super().__init__(numero_sala)
        self.__precio_base = 15000

    def get_precio_base(self):
        """Retorna el precio base de una boleta 3D ($15.000)."""

        return self.__precio_base

    def calcular_precio_total(self, categoria, tiene_membresia):
        """
        Calcula el precio final de un asiento según su categoría
        y si el usuario tiene membresía VIP.

        - Asiento VIP: +$6.000 al precio base
        - Membresía VIP: 15% de descuento sobre el total

        Args:
            categoria: 'normal' o 'vip'
            tiene_membresia: True si el usuario tiene membresía activa
        Returns:
            Precio final como entero
        """
         
        precio = self.__precio_base
        if categoria == "vip":
            precio += 6000
        if tiene_membresia:
            precio = precio * 0.85
        return int(precio)