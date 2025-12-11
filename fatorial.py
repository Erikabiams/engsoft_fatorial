from abc import ABC, abstractmethod
import time

class FactorialStrategy(ABC):
    @abstractmethod
    def calculate(self, n: int) -> int:
        pass

class IterativeFactorial(FactorialStrategy):
    def calculate(self, n: int) -> int:
        if n < 0:
            raise ValueError("Fatorial não é definido para números negativos.")
        resultado = 1
        for i in range(2, n + 1):
            resultado *= i
        return resultado

class RecursiveFactorial(FactorialStrategy):
    def calculate(self, n: int) -> int:
        if n < 0:
            raise ValueError("Fatorial não é definido para números negativos.")
        if n == 0:
            return 1
        return n * self.calculate(n - 1)

class FactorialController:
    def __init__(self, strategy: FactorialStrategy):
        self.strategy = strategy

    def calculo_tempo(self, n: int):
        start = time.perf_counter()
        resultado = self.strategy.calculate(n)
        end = time.perf_counter()
        elapsed_ms = (end - start) * 1000.0
        return resultado, elapsed_ms

def main():
    print("=== Calculadora de Fatorial ===")
    n = int(input("Digite um número inteiro >= 0: "))

    modo = input("Escolha 1 para iterativo ou 2 para recursivo: ").strip().lower()

    if modo == "1" :
        strategy = IterativeFactorial()
    elif modo == "2" :
        strategy = RecursiveFactorial()
    else:
        print("Modo inválido.")
        return

    controller = FactorialController(strategy)
    resultado, time_ms = controller.calculo_tempo(n)

    print(f"\nResultado: {resultado}")
    print(f"Estratégia utilizada: {modo}")
    print(f"Tempo de execução: {time_ms:.6f} ms")

if __name__ == "__main__":
    main()
