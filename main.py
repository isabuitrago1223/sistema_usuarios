from app.usuarios.gestor import GestorUsuarios
from app.config.settings import APP_NAME, APP_VERSION

def menu():
    print(f"\n=== {APP_NAME} v{APP_VERSION} ===")

    gestor = GestorUsuarios()

    while True:
        print("\n1. Registrar usuario")
        print("2. Listar usuarios")
        print("3. Buscar usuario")
        print("4. Salir")

        opcion = input("Seleccione una opción: ")

        try:
            if opcion == "1":
                nombre = input("Nombre: ")
                edad = int(input("Edad: "))
                print(gestor.registrar_usuario(nombre, edad))

            elif opcion == "2":
                print(gestor.listar_usuarios())

            elif opcion == "3":
                nombre = input("Nombre a buscar: ")
                resultado = gestor.buscar_usuario(nombre)
                print(resultado if resultado else "No encontrado")

            elif opcion == "4":
                print("Saliendo...")
                break

            else:
                print("Opción inválida")

        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    menu()