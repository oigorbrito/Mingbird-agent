def converter_data(texto):
    d, m, a = texto.split("/")
    return f"{a}-{m}-{d}"
