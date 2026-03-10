def sort(width: int, height: int, length: int, mass: int) -> str:
    """
    Sort packages based on size and mass.

    Parameters:
        width (int): width in cm
        height (int): height in cm
        length (int): length in cm
        mass (int): mass in kg

    Returns:
        str: stack name (STANDARD, SPECIAL, REJECTED)
    """

    volume = width * height * length

    bulky = volume >= 1_000_000 or max(width, height, length) >= 150
    heavy = mass >= 20

    if bulky and heavy:
        return "REJECTED"
    elif bulky or heavy:
        return "SPECIAL"
    else:
        return "STANDARD"