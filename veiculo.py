class Veiculo:
    def __init__(self, marca, modelo, ano):
        self.__marca = marca
        self.__modelo = modelo
        self.__ano = None
        self.ano = ano

    # Getters e Setters
    @property
    def ano(self):
        return self.__ano

    @ano.setter
    def ano (self, ano):
        if ano > 1985:  # Ano para a criação do primeiro carro
            self.__ano = ano
        else:
            print("Ano inválido")

    def ligar(self):
        print(f"Ligar Veiculo")

    def exibir_info(self):
        print("\n---veiculos---")
        print(f"Marca: {self.__marca}")
        print(f"Modelo: {self.__modelo}")
        print(f"Ano: {self.__ano}")

