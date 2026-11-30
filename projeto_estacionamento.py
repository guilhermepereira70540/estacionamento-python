from abc import ABC, abstractmethod

def reais(centavos: int) -> str:
    return f"R$ {centavos // 100},{centavos % 100:02d}"

class Cobravel(ABC):
    @abstractmethod
    def valor(self) -> int:
        pass

    @abstractmethod
    def descricao(self) -> str:
        pass

class Veiculo(Cobravel):
    def __init__(self, placa: str, horas: int = 0) -> None:
        self.placa = placa.strip().upper()
        self.horas = horas

    @abstractmethod
    def tarifa_hora(self) -> int:
        pass

    @abstractmethod
    def tipo(self) -> str:
        pass

    def valor(self) -> int:
        return self.tarifa_hora() * self.horas

    def descricao(self) -> str:
        return f"{self.tipo()} {self.placa} ({self.horas}h)"

    def __str__(self) -> str:
        return f"{self.descricao()} {reais(self.valor())}"

# veiculo = Veiculo("abc9876")
# TypeError: Can't instantiate abstract class Veiculo
# with abstract methods tarifa_hora, tipo

class Carro(Veiculo):
    def tarifa_hora(self) -> int:
        return 1000

    def tipo(self) -> str:
        return "Carro"

class Moto(Veiculo):
    def valor(self) -> int:
        if self.horas <= 1:
            return 0
        return super().valor() - self.tarifa_hora()

    def tarifa_hora(self) -> int:
        return 500

    def tipo(self) -> str:
        return "Moto"

class Caminhao(Veiculo):
    def __init__(self, placa: str, eixos: int, horas: int = 0) -> None:
        super().__init__(placa, horas)
        self.eixos = eixos

    def tarifa_hora(self) -> int:
        return 800 * self.eixos

    def tipo(self) -> str:
        return f"Caminhão {self.eixos} eixos"

gol = Carro("abc1d23", 3)
scania = Caminhao("cam7f89", 3, 2)
print(gol)
print(scania)

#Carro ABC1D23 (3h) R$ 30,00
#Caminhão 3 eixos CAM7F89 (2h) R$ 48,00

class CarroEletrico(Carro):
    def tarifa_hora(self) -> int:
        return super().tarifa_hora() // 2

    def tipo(self) -> str:
        return "Carro Elétrico"

biz = Moto("mot4e56", 2)
leaf = CarroEletrico("ele1t11", 3)
rapida = Moto("rap2d22", 1)
print(biz)
print(leaf)
print(rapida)

#Carro ABC1D23 (3h) R$ 30,00
#Caminhão 3 eixos CAM7F89 (2h) R$ 48,00
#Moto MOT4E56 (2h) R$ 5,00
#Carro Elétrico ELE1T11 (3h) R$ 15,00
#Moto RAP2D22 (1h) R$ 0,00

def relatorio(veiculos: list[Veiculo]) -> int:
    total = 0

    for veiculo in veiculos:
        print(veiculo)
        total += veiculo.valor()

    print(f"total: {reais(total)}")

    return total

dia: list[Veiculo] = [gol, biz, scania, leaf, rapida]
relatorio(dia)

#Carro ABC1D23 (3h) R$ 30,00
#Caminhão 3 eixos CAM7F89 (2h) R$ 48,00
#Moto MOT4E56 (2h) R$ 5,00
#Carro Elétrico ELE1T11 (3h) R$ 15,00
#Moto RAP2D22 (1h) R$ 0,00
#total: R$ 98,00

def mais_caro(veiculos: list[Veiculo]) -> Veiculo:
    maior = veiculos[0]

    for veiculo in veiculos:
        if veiculo.valor() > maior.valor():
            maior = veiculo

    return maior

def filtrar_por_valor(veiculos: list[Veiculo], minimo: int) -> list[Veiculo]:
    lista: list[Veiculo] = []

    for veiculo in veiculos:
        if veiculo.valor() >= minimo:
            lista.append(veiculo)

    return lista


class Van(Veiculo):
    def tarifa_hora(self) -> int:
        return 1200

    def tipo(self) -> str:
        return "Van"

dia.append(Van("van3c33", 4))
print("mais caro:", mais_caro(dia))
for v in filtrar_por_valor(dia, 3000):
    print(v)

#Carro ABC1D23 (3h) R$ 30,00
#Caminhão 3 eixos CAM7F89 (2h) R$ 48,00
#Moto MOT4E56 (2h) R$ 5,00
#Carro Elétrico ELE1T11 (3h) R$ 15,00
#Moto RAP2D22 (1h) R$ 0,00
#total: R$ 98,00
#mais caro: Caminhão 3 eixos CAM7F89 (2h) R$ 48,00
#Carro ABC1D23 (3h) R$ 30,00
#Caminhão 3 eixos CAM7F89 (2h) R$ 48,00
#Van VAN3C33 (4h) R$ 48,00

def total_eixos(veiculos: list[Veiculo]) -> int:
    total = 0

    for veiculo in veiculos:
        if isinstance(veiculo, Caminhao):
            total += veiculo.eixos

    return total

print(total_eixos(dia))
#3

class Lavagem(Cobravel):
    def __init__(self, placa: str, completa: bool) -> None:
        self.placa = placa.strip().upper()
        self.completa = completa

    def valor(self) -> int:
        if self.completa:
            return 6000
        return 2500

    def descricao(self) -> str:
        if self.completa:
            return f"Lavagem completa {self.placa}"
        return f"Lavagem simples {self.placa}"

def fechar_caixa(itens: list[Cobravel]) -> int:
    total = 0

    for item in itens:
        print(f"{item.descricao()} {reais(item.valor())}")
        total += item.valor()

    print(f"caixa do dia: {reais(total)}")
    return total

itens: list[Cobravel] = [gol, Lavagem("abc1d23", completa=True),
                         biz, Lavagem("mot4e56", completa=False)]
fechar_caixa(itens)

#Carro ABC1D23 (3h) R$ 30,00
#Lavagem completa ABC1D23 R$ 60,00
#Moto MOT4E56 (2h) R$ 5,00
#Lavagem simples MOT4E56 R$ 25,00
#caixa do dia: R$ 120,00

class Patio:
    def __init__(self, capacidade: int) -> None:
        self.capacidade = capacidade
        self.veiculos: list[Veiculo] = []

    def entrar(self, veiculo: Veiculo) -> bool:
        if len(self.veiculos) >= self.capacidade:
            print(f"patio lotado: {veiculo.placa} nao entrou")
            return False

        for v in self.veiculos:
            if v.placa == veiculo.placa:
                print(f"placa ja esta no patio: {veiculo.placa}")
                return False

        self.veiculos.append(veiculo)
        return True

    def sair(self, placa: str, horas: int) -> int:
        placa_busca = placa.strip().upper()

        for v in self.veiculos:
            if v.placa == placa_busca:
                v.horas = horas
                self.veiculos.remove(v)
                return v.valor()

        print(f"placa nao encontrada: {placa_busca}")
        return 0

    def ocupacao(self) -> str:
        return f"{len(self.veiculos)}/{self.capacidade} vagas ocupadas"

patio = Patio(2)
patio.entrar(Carro("aaa1a11"))
patio.entrar(Moto("bbb2b22"))
patio.entrar(Van("ccc3c33"))
print(patio.ocupacao())
print("saida AAA1A11:", reais(patio.sair("aaa1a11", 2)))
print(patio.ocupacao())

#patio lotado: CCC3C33 nao entrou
#2/2 vagas ocupadas
#saida AAA1A11: R$ 20,00
#1/2 vagas ocupadas

##.

#este comentário simula uma mudança
