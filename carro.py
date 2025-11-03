from veiculo import Veiculo


class Carro(Veiculo):
    def __init__(self, marca, modelo,ano, num_portas):
        self.__num_portas = None
        self.num_portas = num_portas
        super().__init__(marca, modelo, ano)

    # Getters e Setters
    @property
    def num_portas(self):
        return self.__num_portas

    @num_portas.setter
    def num_portas(self, num_portas):
        if num_portas <= 4:
            self.__num_portas = num_portas
        else:
            print(f"Numero de portas invalido")


    def exibir_info(self):
        super().exibir_info()
        print("Portas:",self.__num_portas)

    def ligar(self):
        print(f"Carro ligado!")


