registros = []
usuarios_unicos = set()


def agregar_registro(usuario, numero, resultado):
    registro = {
        "usuario": usuario,
        "numero": numero,
        "resultado": resultado
    }

    registros.append(registro)
    usuarios_unicos.add(usuario)


def mostrar_registros():
    if not registros:
        print("\nNo hay registros")
        return

    print("\n===== REGISTROS =====")

    for i, registro in enumerate(registros, start=1):
        print(f"\nRegistro #{i}")

        for clave, valor in registro.items():
            print(f"{clave}: {valor}")


def mostrar_ultimos_registros():
    if not registros:
        print("\nNo hay registros")
        return

    print("\n===== ÚLTIMOS REGISTROS =====")

    ultimos = registros[-5:]

    for i, registro in enumerate(ultimos, start=1):
        print(f"\nRegistro reciente #{i}")

        for clave, valor in registro.items():
            print(f"{clave}: {valor}")


def mostrar_estadisticas():
    if not registros:
        print("\nNo hay datos")
        return

    resultados = [
        r["resultado"] for r in registros
    ]

    promedio = sum(resultados) / len(resultados)

    print("\n===== ESTADÍSTICAS =====")
    print(f"Total registros: {len(registros)}")
    print(f"Usuarios únicos: {len(usuarios_unicos)}")
    print(f"Promedio: {promedio:.2f}")
    print(f"Máximo: {max(resultados):.2f}")
    print(f"Mínimo: {min(resultados):.2f}")