



def mitjana(lectures):
    """Retorna la mitjana de les lectures, o None si la llista és buida."""
    if len(lectures) == 0:
        return None
    return sum(lectures) / len(lectures)


if __name__ == "__main__":
    print(mitjana([21.0, 22.0, 23.0]))   # 22.0
    print(mitjana([]))                   # None