"""Simulador educacional: dados fictícios e operações apenas em memória."""

from dataclasses import dataclass, field
from decimal import Decimal, InvalidOperation


CENTAVOS = Decimal("0.01")
LIMITE_SAQUE = Decimal("500.00")
LIMITE_SAQUES = 3


def valor_monetario(entrada):
    """Converte uma entrada positiva com até duas casas decimais."""
    try:
        valor = Decimal(str(entrada).strip().replace(",", "."))
        if not valor.is_finite() or valor <= 0 or valor != valor.quantize(CENTAVOS):
            raise ValueError("Informe um valor positivo com até duas casas decimais.")
        return valor.quantize(CENTAVOS)
    except (InvalidOperation, ValueError):
        raise ValueError("Informe um valor positivo com até duas casas decimais.") from None


@dataclass
class Conta:
    numero: int
    usuario: str
    agencia: str = "0001"
    saldo: Decimal = Decimal("0.00")
    numero_saques: int = 0
    extrato: list = field(default_factory=list)

    def depositar(self, valor):
        valor = valor_monetario(valor)
        self.saldo += valor
        self.extrato.append(f"Depósito: +R$ {valor:.2f}")

    def sacar(self, valor):
        valor = valor_monetario(valor)
        if valor > self.saldo:
            raise ValueError("Saldo insuficiente.")
        if valor > LIMITE_SAQUE:
            raise ValueError("Valor acima do limite de saque.")
        if self.numero_saques >= LIMITE_SAQUES:
            raise ValueError("Limite de saques por sessão atingido.")
        self.saldo -= valor
        self.numero_saques += 1
        self.extrato.append(f"Saque: -R$ {valor:.2f}")

    def transferir(self, destino, valor):
        valor = valor_monetario(valor)
        if destino is self:
            raise ValueError("Escolha outra conta para a transferência.")
        if valor > self.saldo:
            raise ValueError("Saldo insuficiente.")
        self.saldo -= valor
        destino.saldo += valor
        self.extrato.append(f"Transferência enviada: -R$ {valor:.2f} (conta {destino.numero})")
        destino.extrato.append(f"Transferência recebida: +R$ {valor:.2f} (conta {self.numero})")

    def exibir_extrato(self):
        movimentos = "\n".join(self.extrato) or "Não foram feitas movimentações."
        return f"{movimentos}\nSaldo: R$ {self.saldo:.2f}"


class Banco:
    def __init__(self):
        self.usuarios = {}
        self.contas = {}

    def criar_usuario(self, identificador, nome):
        identificador, nome = identificador.strip().casefold(), nome.strip()
        if not identificador or not nome:
            raise ValueError("Identificador e nome fictícios são obrigatórios.")
        if identificador in self.usuarios:
            raise ValueError("Usuário já cadastrado.")
        self.usuarios[identificador] = nome

    def criar_conta(self, identificador):
        identificador = identificador.strip().casefold()
        if identificador not in self.usuarios:
            raise ValueError("Usuário não encontrado.")
        numero = len(self.contas) + 1
        conta = Conta(numero, identificador)
        self.contas[numero] = conta
        return conta

    def localizar_conta(self, numero):
        try:
            return self.contas[int(numero)]
        except (KeyError, ValueError, TypeError):
            raise ValueError("Conta não encontrada.") from None


MENU = """
[d] Depositar
[s] Sacar
[e] Extrato
[t] Transferir
[nu] Novo usuário fictício
[nc] Criar conta
[lc] Listar contas
[q] Sair
=> """


def main():
    banco = Banco()
    print("Simulador educacional. Use apenas nomes e identificadores fictícios.")
    while True:
        try:
            opcao = input(MENU).strip().lower()
            if opcao == "q":
                print("Sessão encerrada. Os dados fictícios não foram persistidos.")
                break
            if opcao == "nu":
                banco.criar_usuario(input("Identificador fictício: "), input("Nome fictício: "))
                print("Usuário criado.")
            elif opcao == "nc":
                conta = banco.criar_conta(input("Identificador fictício: "))
                print(f"Conta criada: agência {conta.agencia}, número {conta.numero}.")
            elif opcao == "lc":
                if not banco.contas:
                    print("Nenhuma conta cadastrada.")
                for conta in banco.contas.values():
                    print(f"Agência {conta.agencia} | Conta {conta.numero} | Titular: {banco.usuarios[conta.usuario]}")
            elif opcao in {"d", "s", "e", "t"}:
                conta = banco.localizar_conta(input("Número da conta: "))
                if opcao == "e":
                    print(conta.exibir_extrato())
                    continue
                if opcao == "d":
                    conta.depositar(input("Valor do depósito: "))
                elif opcao == "s":
                    conta.sacar(input("Valor do saque: "))
                else:
                    destino = banco.localizar_conta(input("Conta de destino: "))
                    conta.transferir(destino, input("Valor da transferência: "))
                print(f"Operação concluída. Saldo: R$ {conta.saldo:.2f}")
            else:
                print("Opção inválida.")
        except ValueError as erro:
            print(f"Operação não realizada: {erro}")
        except (EOFError, KeyboardInterrupt):
            print("\nSessão encerrada.")
            break


if __name__ == "__main__":
    main()
