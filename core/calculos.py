def calcular(numero: int) -> float:

    if numero == 0:
        raise ZeroDivisionError(
            "No se puede dividir entre cero"
        )

    return 10 / numero