class Fila:
    def __init__(self):
        self.itens = []

    def push(self, item, prioridade):
        self.itens.append((prioridade, item))

    def pop(self):
        self.itens.sort(key=lambda x: x[0])
        return self.itens.pop()[1]
