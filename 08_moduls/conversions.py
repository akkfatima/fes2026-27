



def celsius_a_kelvin(celsius):
    """Converteix graus Celsius a kelvins."""
    return celsius + 273.15


def milivolts_a_volts(milivolts):
    """Converteix milivolts a volts."""
    return milivolts / 1000


if __name__ == "__main__":
    print(celsius_a_kelvin(25.0))     
    print(milivolts_a_volts(3300))    