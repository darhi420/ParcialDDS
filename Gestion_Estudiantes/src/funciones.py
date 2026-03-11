def maxima_nota(notas):
    if not notas:
        return None

    notas_validas = [n for n in notas if 0 <= n <= 5]

    if not notas_validas:
        return None

    return max(notas_validas)