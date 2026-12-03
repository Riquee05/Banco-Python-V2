# Banco Python — versão 2

Simulador bancário em Python para praticar regras de negócio, orientação a objetos, validação de entradas e testes automatizados.

**Categoria:** projeto educacional, sem movimentação financeira real.

## Funcionalidades

- Cadastro de usuários fictícios e criação de contas independentes.
- Depósito, saque, transferência entre contas e extrato.
- Validação de saldo, valor, limite de saque e quantidade de saques por sessão.
- Histórico de movimentações por conta e cálculo monetário com Decimal.
- Operações em memória; os dados são descartados ao encerrar.

## Como executar

Requer Python 3.8 ou superior, sem bibliotecas externas.

```bash
python banco_Python_V2.py
```

Crie um usuário fictício com a opção `nu`, depois uma conta com `nc`. Utilize apenas informações inventadas. O programa não solicita documentos reais e não acessa serviços bancários.

## Testes automatizados

```bash
python -m unittest -v
```

Os testes cobrem depósito, saque, limites, transferências, validação monetária, cadastro e independência das contas.

## Arquivos

- [banco_Python_V2.py](banco_Python_V2.py) — modelo em memória, regras de negócio e interface de terminal.
- [test_banco.py](test_banco.py) — testes unitários com unittest.
- [Diagrama original](Diagrama%20sem%20nome.drawio) — registro de modelagem do estudo inicial.

## Escopo

A revisão do projeto corrige a integração do menu e as operações da versão inicial, com testes de regressão. O simulador não possui autenticação, persistência de dados, controles de segurança de um banco real ou processamento de pagamentos.
