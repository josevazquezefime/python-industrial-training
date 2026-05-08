RANGO_VALIDO = (1, 100)


def validar_usuario(usuario: str) -> str:

    if not usuario:
        raise ValueError(
            "Usuario vacío"
        )

    if any(
        char.isdigit()
        for char in usuario
    ):
        raise ValueError(
            "El usuario no debe contener números"
        )

    return usuario


def validar_numero(numero: int) -> int:

    minimo, maximo = RANGO_VALIDO

    if numero == 0:
        raise ZeroDivisionError(
            "División entre cero"
        )

    if not minimo <= numero <= maximo:
        raise ValueError(
            f"Número fuera de rango "
            f"({minimo}-{maximo})"
        )

    return numero