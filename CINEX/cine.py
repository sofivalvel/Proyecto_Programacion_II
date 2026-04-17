import os
import pickle
ARCHIVO_USUARIOS  = "usuarios_cine.pkl"
ARCHIVO_FUNCIONES = "funciones_cine.pkl"

from utilidades import eliminar_tildes
from usuario import Usuario
from Funcion import Funcion
from sala import Sala2D, Sala3D
from compra import Compra

# ─── Lista de usuarios ───────────────────────────────────────
lista_usuarios = [
    Usuario(123, "Juan Perez",       False),
    Usuario(124, "Maria Gomez",      True),
    Usuario(125, "Carlos Rodriguez", False),
    Usuario(126, "Ana Martinez",     True),
    Usuario(127, "Luis Fernandez",   False),
]

# ─── Lista de usuarios ───────────────────────────────────────
lista_usuarios = [
    Usuario(123, "Juan Perez",       False),
    Usuario(124, "Maria Gomez",      True),
    Usuario(125, "Carlos Rodriguez", False),
    Usuario(126, "Ana Martinez",     True),
    Usuario(127, "Luis Fernandez",   False),
]

funciones = [
    Funcion("Interestelar", 169, "Ciencia Ficcion", 2014, "2D", "Lun 20/04 - 14:00", "14:00", Sala2D(1)),
    Funcion("Interestelar", 169, "Ciencia Ficcion", 2014, "2D", "Jue 23/04 - 18:00", "18:00", Sala2D(1)),
    Funcion("Interestelar", 169, "Ciencia Ficcion", 2014, "3D", "Mar 21/04 - 20:00", "20:00", Sala3D(2)),
    Funcion("Interestelar", 169, "Ciencia Ficcion", 2014, "3D", "Sab 25/04 - 21:00", "21:00", Sala3D(2)),

    Funcion("Avatar",       162, "Ciencia Ficcion", 2009, "3D", "Mie 22/04 - 19:00", "19:00", Sala3D(3)),
    Funcion("Avatar",       162, "Ciencia Ficcion", 2009, "3D", "Dom 26/04 - 20:00", "20:00", Sala3D(3)),

    Funcion("The Matrix",   136, "Ciencia Ficcion", 1999, "2D", "Lun 20/04 - 16:00", "16:00", Sala2D(4)),
    Funcion("The Matrix",   136, "Ciencia Ficcion", 1999, "2D", "Vie 24/04 - 17:00", "17:00", Sala2D(4)),

    Funcion("Titanic",      195, "Romance",         1997, "2D", "Mar 21/04 - 15:00", "15:00", Sala2D(5)),
    Funcion("Titanic",      195, "Romance",         1997, "2D", "Sab 25/04 - 18:00", "18:00", Sala2D(5)),

    Funcion("El Conjuro",   112, "Terror",          2008, "3D", "Jue 23/04 - 21:00", "21:00", Sala3D(6)),
    Funcion("El Conjuro",   112, "Terror",          2008, "3D", "Vie 24/04 - 22:30", "22:30", Sala3D(6)),

    Funcion("John Wick",    101, "Accion",          2014, "2D", "Mie 22/04 - 17:00", "17:00", Sala2D(2)),
    Funcion("John Wick",    101, "Accion",          2014, "3D", "Dom 26/04 - 19:00", "19:00", Sala3D(1)),
]

def comprar_membresia(usuario):
    """
    Gestiona la compra de membresía VIP para un usuario.

    Muestra los beneficios y el precio, luego solicita confirmación.
    Si el usuario ya tiene membresía, informa y termina.

    Parámetro: usuario pasa a objeto Usuario sobre el que se activa la membresía.

    """

    if usuario.get_membresia():
        print(f"\n{usuario.get_nombre()}, ¡ya cuentas con membresía VIP activa!")
        return

    print("\n  ╔══════════════════════════════════════╗")
    print("  ║        MEMBRESÍA VIP - CINEX         ║")
    print("  ╠══════════════════════════════════════╣")
    print("  ║  ✔ 15% de descuento en cualquier     ║")
    print("  ║    función (2D o 3D)                 ║")
    print("  ║  ✔ Aplica en asientos normal y VIP   ║")
    print("  ║  ✔ Descuento aplicado automáticamente║")
    print("  ╠══════════════════════════════════════╣")
    print("  ║  Precio membresía: $30.000           ║")
    print("  ╚══════════════════════════════════════╝")

    # Ciclo hasta que el usuario responda si o no

    while True:
        respuesta = eliminar_tildes(input("\n¿Deseas adquirir la membresía VIP? (si/no): "))

        if respuesta == "si":
            usuario.activar_membresia()
            print("\n¡Membresía VIP activada! Ya tienes 15% de descuento.")
            break
        elif respuesta == "no":
            print("\nActivación cancelada.")
            break
        else:
            print("Respuesta no válida. Escribe 'si' o 'no'.")

def flujo_compra(lista_usuarios, funciones):
    """
    Controla el proceso completo de compra de boletas:

    1. Identifica al usuario (login o registro)
    2. Busca la película solicitada en la cartelera
    3. Muestra funciones disponibles y permite elegir una
    4. Muestra el tablero de asientos de la sala
    5. Solicita y valida los asientos deseados
    6. Calcula el precio total (con o sin descuento VIP)
    7. Muestra resumen y solicita confirmación
    8. Registra la compra y muestra el ticket

    """

    print("\n  ╔══════════════════════════════════════╗")
    print("  ║     ANTES DE CONTINUAR...            ║")
    print("  ╠══════════════════════════════════════╣")
    print("  ║  Para realizar tu compra debes       ║")
    print("  ║  ingresar tu ID de usuario o         ║")
    print("  ║  registrarte si eres nuevo.          ║")
    print("  ╚══════════════════════════════════════╝")

    # Paso 1: identificar quién está comprando
    usuario = identificar_usuario(lista_usuarios)

    # Paso 2: pedir el nombre de la película y normalizarlo para la búsqueda
    while True:
        titulo = eliminar_tildes(input("\nIngrese el nombre de la película: ").strip())
        if titulo:
            break
        print("Debe ingresar un nombre.")

    # Paso 3: buscar funciones que coincidan con el título ingresado
    resultados = Funcion.buscar_funciones(funciones, titulo)

    if not resultados:
        print(f"No se encontró '{titulo}' en cartelera.")
        return
    
    # Paso 4: mostrar funciones encontradas con su estado de disponibilidad
    print(f"\nFunciones disponibles para '{titulo.upper()}':")
    print("  ══════════════════════════════════════")

    for i, f in enumerate(resultados, 1):
        sala = f.get_sala()

        if f.esta_llena():
            estado = "NO DISPONIBLE"
        else:
            estado = ""

        print(f"  {i}. {f.get_tipo_funcion()} | {f.get_dia_funcion()} | Sala {sala.get_numero_sala()} {estado}")
    
    # Si todas las funciones están llenas, no se puede continuar
    todas_llenas = True

    for f in resultados:
        if not f.esta_llena():
            todas_llenas = False
            break

    if todas_llenas:
        print("\nNo hay funciones disponibles para esta película.")
        return
    
    # Paso 5: el usuario elige una función disponible
    while True:
        try:
            op = int(input("\nSeleccione el número de función: "))
            if 1 <= op <= len(resultados):
                funcion_elegida = resultados[op - 1]
                if funcion_elegida.esta_llena():
                    print("Esta función no está disponible. Seleccione otra.")
                    continue
                break
            print(f"Ingrese un número entre 1 y {len(resultados)}.")
        except ValueError:
            print("Ingrese un número válido.")

    # Paso 6: mostrar el mapa de asientos de la sala elegida
    sala = funcion_elegida.get_sala()
    sala.mostrar_tablero()

    # Paso 7: pedir y validar los asientos que desea el usuario
    asientos_elegidos = pedir_asientos(sala)

    # Paso 8: calcular el precio de cada asiento según categoría y membresía
    precio_por_asiento = []
    for cod in asientos_elegidos:
        categoria = sala.obtener_categoria(cod)
        precio = sala.calcular_precio_total(categoria, usuario.get_membresia())
        precio_por_asiento.append(precio)

    total = sum(precio_por_asiento)

    # Paso 9: mostrar resumen detallado antes de confirmar
    print("\n═════════ RESUMEN DE COMPRA ══════════\n")

    for i in range(len(asientos_elegidos)):
        cod = asientos_elegidos[i]
        precio = precio_por_asiento[i]
        categoria = sala.obtener_categoria(cod)

        print(f"Asiento {cod} ({categoria.upper()}): ${precio}")

    print("══════════════════════════════════════")

    if usuario.get_membresia():
        print("Membresía VIP aplicada (15% de descuento)")
    else:
        print("Sin membresía VIP")

    print("══════════════════════════════════════")
    print(f"TOTAL: ${total}")

    # Paso 10: confirmar o cancelar la compra
    while True:
        confirmar = eliminar_tildes(input("\n¿Confirmar compra? (si/no): "))
        if confirmar == "si":
            print("Compra confirmada.")
            break
        elif confirmar == "no":
            print("Compra cancelada.")
            return
        else:
            print("Entrada no reconocida. Intente de nuevo.")

    # Paso 11: registrar la compra y mostrar el ticket final
    funcion_elegida.ocupar_asientos(asientos_elegidos)
    compra = Compra(usuario, funcion_elegida, asientos_elegidos, total)
    usuario.agregar_compra(compra)
    compra.mostrar_ticket()

def buscar_usuario_por_id(lista_usuarios, id_buscado):

    """
    Recorre la lista de usuarios y retorna el objeto Usuario cuyo ID coincida.
    Si no encuentra ninguno, retorna None.
    Parámetro: id_buscado → número entero con el ID a buscar.
    """
    for u in lista_usuarios:
        if u.get_id_usuario() == id_buscado:
            return u
    return None

def registrar_nuevo_usuario(lista_usuarios):
    """
    Solicita y valida los datos para crear un nuevo usuario:
    - ID: numérico, positivo, máximo 3 dígitos y que no exista ya en la lista
    - Nombre: no puede estar vacío
    Agrega el nuevo usuario a lista_usuarios y lo retorna.
    """

    # Validación del ID con todas las condiciones necesarias
    while True:
        try:
            id_ingresado = int(input("Ingrese su ID de usuario (máximo 3 números): ").strip())
            if id_ingresado <= 0:
                print("El ID debe ser un número positivo.")
            elif len(str(id_ingresado)) > 3:
                print("El ID debe tener máximo 3 dígitos.")
            elif buscar_usuario_por_id(lista_usuarios, id_ingresado):
                print(f"Ya existe un usuario con el ID {id_ingresado}. Ingrese uno diferente.")
            else:
                break
        except ValueError:
            print("El ID debe ser numérico. No se permiten letras ni símbolos.")

    # Validación del nombre
    while True:
        nombre = input("Ingrese su nombre y apellido: ").strip()
        if nombre:
            break
        print("El nombre no puede estar vacío.")

    nuevo = Usuario(id_ingresado, nombre, False)
    lista_usuarios.append(nuevo)

    print(f"Usuario registrado. Su ID es: {nuevo.get_id_usuario()}")
    return nuevo
    
def identificar_usuario(lista_usuarios):

    """
    Pregunta al usuario si ya está registrado o es nuevo.
    - Opción 1: busca por ID en lista_usuarios y retorna el objeto si existe
    - Opción 2: llama a registrar_nuevo_usuario() y retorna el nuevo objeto
    Repite hasta obtener un usuario válido.
    """

    while True:
        print("\n  ╔══════════════════════════════════════╗")
        print("  ║           ACCESO DE USUARIO          ║")
        print("  ╠══════════════════════════════════════╣")
        print("  ║  ¿Ya tienes una cuenta en el cine?   ║")
        print("  ║                                      ║")
        print("  ║  1. Sí, ya estoy registrado          ║")
        print("  ║  2. No, quiero registrarme           ║")
        print("  ╚══════════════════════════════════════╝")

        try:
            entrada = (int(input("\nSelecciona una opción (1 o 2): ").strip()))
        except ValueError:
            print("Ingresa solo números (1 o 2).")
            continue

        if entrada == 1:
            print("\n  ═══════════ INICIO DE SESIÓN ═══════════")

            while True:
                try:
                    id_usuario = int(input("Ingresa tu ID de usuario: ").strip())

                    if id_usuario <= 0:
                        print("El ID debe ser un número positivo.")

                    elif len(str(id_usuario)) > 3:
                        print("El ID debe tener máximo 3 dígitos.")

                    else:
                        usuario = buscar_usuario_por_id(lista_usuarios, id_usuario)

                        if usuario:
                            print(f"\n¡Bienvenido de nuevo, {usuario.get_nombre()}!")
                            return usuario
                        else:
                            print("No encontramos ese ID. Intenta nuevamente o regístrate.")

                except ValueError:
                    print("El ID debe ser numérico. No se permiten letras ni símbolos.")

        elif entrada == 2:
            print("\n  ══════ REGISTRO DE NUEVO USUARIO ══════\n")
            return registrar_nuevo_usuario(lista_usuarios)

        else:
            print("Opción no válida. Elige 1 o 2.")


def pedir_asientos(sala):

    """
    Solicita al usuario los códigos de asiento que desea reservar.

    Valida que:
    - No esté vacío el input
    - No supere 8 asientos por compra
    - Cada asiento exista en la sala
    - Ningún asiento esté ya ocupado
    - No haya asientos repetidos en la misma compra

    Retorna la lista de códigos válidos.
    Parámetro: sala pasa a objeto Sala2D o Sala3D sobre el que se validan los asientos.
    """

    while True:
        entrada = input("Ingrese los asientos separados por espacio (ej: A1 B3 E2): ").strip().upper()

        if not entrada:
            print("Debe ingresar al menos un asiento.\n")
            continue
        codigos = entrada.split()
 
        if len(codigos) > 42:
            print("Solo puede reservar máximo 8 asientos.\n")
            continue

        codigos = entrada.split()
        validos = True

        for cod in codigos:
            if not sala.asiento_existe(cod):
                print(f"El asiento '{cod}' no existe en esta sala.\n")  
                validos = False
                break
            if sala.esta_ocupado(cod):
                print(f"El asiento '{cod}' ya está ocupado.\n")
                validos = False
                break

        # Verificar que no se repita ningún asiento en la misma compra
        if validos and len(codigos) != len(set(codigos)):
            print("No puede repetir asientos en la misma compra.\n")
            validos = False

        if validos:
            return codigos


def cargar_datos(lista_usuarios, funciones):
    """
    Carga los datos guardados desde los archivos .pkl al iniciar el programa.
    Usa global para sobreescribir lista_usuarios y funciones en memoria.
    Si los archivos no existen o están vacíos, conserva los datos por defecto
    definidos al inicio del archivo.
    """
    # Usuarios
    if os.path.exists(ARCHIVO_USUARIOS) and os.path.getsize(ARCHIVO_USUARIOS) > 0:
        try:
            with open(ARCHIVO_USUARIOS, "rb") as archivo:
                lista_usuarios = pickle.load(archivo)
                print("Usuarios cargados correctamente.")
        except Exception as e:
            print(f"Error al cargar usuarios: {e}")
    else:
        print("Usando usuarios por defecto.")

    # Funciones
    if os.path.exists(ARCHIVO_FUNCIONES) and os.path.getsize(ARCHIVO_FUNCIONES) > 0:
        try:
            with open(ARCHIVO_FUNCIONES, "rb") as archivo:
                funciones = pickle.load(archivo)
                print("Funciones cargadas correctamente.")
        except Exception as e:
            print(f"Error al cargar funciones: {e}")
    else:
        print("Usando funciones por defecto.")

    return lista_usuarios, funciones

def guardar_datos(lista_usuarios, funciones):

    """
    Guarda el estado actual de lista_usuarios y funciones en archivos .pkl.
    Solo se llama al salir por la opción 5 del menú.
    Si ocurre un error al guardar, lo informa sin cerrar el programa.
    """
    try:
        with open(ARCHIVO_USUARIOS, "wb") as archivo:
            pickle.dump(lista_usuarios, archivo)

        with open(ARCHIVO_FUNCIONES, "wb") as archivo:
            pickle.dump(funciones, archivo)

        print("Datos guardados correctamente.")
    except Exception as e:
        print(f"Error al guardar datos: {e}")

def menu_principal():

    """
    Punto de entrada principal del programa.
    Carga los datos al iniciar y presenta el menú en bucle hasta que
    el usuario elija salir. Cada opción delega en la función correspondiente.
    """

    usuarios = lista_usuarios
    funcioness = funciones

    usuarios, funcioness = cargar_datos(usuarios, funciones)

    while True:
        print("\n  ╔══════════════════════════════════════╗")
        print("  ║             CINEX - MENÚ             ║")
        print("  ╠══════════════════════════════════════╣")
        print("  ║  1. Ver cartelera                    ║")
        print("  ║  2. Comprar boleta(s)                ║")
        print("  ║  3. Ver mis compras                  ║")
        print("  ║  4. Comprar membresía VIP            ║")
        print("  ║  5. Salir                            ║")
        print("  ╚══════════════════════════════════════╝")

        try:
            opcion = int(input("\nSeleccione una opción: "))
        except ValueError:
            print("Ingrese un número válido.")
            continue

        # Opción 1: muestra todas las películas en cartelera sin repetir título
        if opcion == 1:
            print("\n  ════════ CARTELERA | 20-26 ABRIL ═══════")
            titulos_vistos = []
            for f in funcioness:
                titulo_norm = eliminar_tildes(f.get_titulo())
                if titulo_norm not in titulos_vistos:
                    titulos_vistos.append(titulo_norm)
                    print(f"  \n{f.get_titulo().upper()} ({f.get_año()}) | {f.get_genero()} | {f.get_duracion()} min\n")
                sala = f.get_sala()
                print(f"  {f.get_tipo_funcion()} | Sala {sala.get_numero_sala()} | {f.get_dia_funcion()}")
            print()

        # Opción 2: inicia el flujo completo de compra de boletas
        elif opcion == 2:
            flujo_compra(usuarios, funcioness)

        # Opción 3: muestra el historial de compras de un usuario por ID
        elif opcion == 3:

            try:
                id = int(input("\nIngrese su ID: "))
            except ValueError:
                print("ID inválido.")
                continue

            usuario = buscar_usuario_por_id(usuarios, id)
            if usuario:
                compras = usuario.get_historial_compras()

                if not compras:
                    print("\nNo tienes compras registradas.")
                else:
                    print("\n   ════════ HISTORIAL DE COMPRAS ════════")
                    for compra in compras:
                        compra.mostrar_ticket()
            else:
                print("Usuario no encontrado.")

        # Opción 4: activa membresía VIP para un usuario existente
        elif opcion == 4:
            try:
                id = int(input("\nIngrese su ID: "))
            except ValueError:
                print("  ID inválido.")
                continue
            usuario = buscar_usuario_por_id(usuarios, id)
            if usuario:
                comprar_membresia(usuario)
            else:
                print("Usuario no encontrado.")

        # Opción 5: guarda todo y cierra el programa
        elif opcion == 5:
            guardar_datos(usuarios, funcioness)
            print("\n¡Hasta luego! Gracias por visitar CineX.\n")
            break

        else:   
            print("Opción no válida. Intente de nuevo.")

if __name__ == "__main__":
    menu_principal()