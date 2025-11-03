from veiculo import Veiculo


class Moto(Veiculo):
    def __init__(self, modelo, marca, ano, cilindradas):
        self.__cilindradas = None
        self.cilindradas = cilindradas
        super().__init__(marca, modelo, ano)

    # Getters e Setters
    @property
    def cilindradas(self):
        return self.__cilindradas

    @cilindradas.setter
    def cilindradas(self, cilindradas):
        if cilindradas >= 50 and cilindradas <=150:
            self._cilindradas = cilindradas
        else:
            print("Cilindradas insuficiente")

    def ligar(self):
        print(f"Moto roncando!")
