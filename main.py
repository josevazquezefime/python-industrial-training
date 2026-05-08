from core.validaciones import (
    validar_usuario,
    validar_numero
)

from core.calculos import calcular

from core.registros import (
    agregar_registro,
    mostrar_registros,
    mostrar_ultimos_registros,
    mostrar_estadisticas
)

from core.persistencia import (
    guardar_registro_csv
)

from core.logger_config import logger


def capturar_datos():
    usuario = "desconocido"

    try:
        usuario = input(
            "Usuario: "
        ).strip()

        usuario = validar_usuario(usuario)

        entrada = input(
            "Número (1-100): "
        ).strip()

        numero = int(entrada)

        numero = validar_numero(numero)

        resultado = calcular(numero)

        agregar_registro(
            usuario,
            numero,
            resultado
        )

        guardar_registro_csv(
            usuario,
            numero,
            resultado
        )

        logger.info(
            f"Usuario={usuario} | "
            f"Número={numero} | "
            f"Resultado={resultado}"
        )

        print(f"\nResultado: {resultado}")

    except Exception as e:

        logger.error(
            f"Usuario={usuario} | "
            f"Error={str(e)}",
            exc_info=True
        )

        print(f"\nError: {e}")


def menu():
    print("\n===== SISTEMA =====")
    print("1. Capturar datos")
    print("2. Mostrar registros")
    print("3. Últimos registros")
    print("4. Estadísticas")
    print("5. Salir")


def main():
    logger.info("Sistema iniciado")

    while True:

        menu()

        opcion = input(
            "Opción: "
        ).strip()

        if opcion == "1":
            capturar_datos()

        elif opcion == "2":
            mostrar_registros()

        elif opcion == "3":
            mostrar_ultimos_registros()

        elif opcion == "4":
            mostrar_estadisticas()

        elif opcion == "5":

            logger.info(
                "Sistema finalizado"
            )

            print(
                "\nSistema finalizado."
            )

            break

        else:

            logger.warning(
                f"Opción inválida: {opcion}"
            )

            print(
                "\nOpción inválida"
            )


if __name__ == "__main__":
    main()