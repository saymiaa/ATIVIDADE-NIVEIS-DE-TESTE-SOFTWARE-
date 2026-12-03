"""
Software A - Sistema de Cadastro de Bebidas (versão 1.0)
Atividade: Níveis de Teste de Software
"""

bebidas = []  # lista de dicionários: {"nome", "preco", "quantidade"}


def buscar_bebida(nome):
    """Retorna o dicionário da bebida (ignora maiúsculas/minúsculas) ou None."""
    for b in bebidas:
        if b["nome"].lower() == nome.strip().lower():
            return b
    return None


def cadastrar_bebida(nome, preco, quantidade):
    """Cadastra uma bebida. Retorna (sucesso, mensagem)."""
    nome = nome.strip()
    if nome == "":
        return False, "O nome não pode ser vazio."
    if preco <= 0:
        return False, "O preço deve ser maior que zero."
    if quantidade < 0:
        return False, "A quantidade não pode ser negativa."
    if buscar_bebida(nome) is not None:
        return False, "Bebida já cadastrada."
    bebidas.append({"nome": nome, "preco": float(preco), "quantidade": int(quantidade)})
    return True, "Bebida cadastrada com sucesso."


def listar_bebidas():
    """Retorna uma cópia da lista de bebidas cadastradas."""
    return list(bebidas)


def vender_bebida(nome, quantidade):
    """Registra a venda e reduz o estoque. Retorna (sucesso, mensagem)."""
    bebida = buscar_bebida(nome)
    if bebida is None:
        return False, "Bebida não encontrada."
    if quantidade <= 0:
        return False, "Quantidade inválida."
    if quantidade > bebida["quantidade"]:
        return False, "Estoque insuficiente."
    bebida["quantidade"] -= quantidade
    return True, f"Venda realizada. Estoque restante: {bebida['quantidade']}"


def remover_bebida(nome):
    """Remove uma bebida do cadastro. Retorna (sucesso, mensagem)."""
    bebida = buscar_bebida(nome)
    if bebida is None:
        return False, "Bebida não encontrada."
    bebidas.remove(bebida)
    return True, "Bebida removida."


def calcular_valor_estoque():
    """Retorna o valor total do estoque (preço x quantidade de cada bebida)."""
    total = 0
    for b in bebidas:
        total += b["preco"] * b["quantidade"]
    return round(total, 2)


def ler_numero(texto, tipo):
    try:
        return tipo(input(texto).replace(",", "."))
    except ValueError:
        return None


def main():
    while True:
        print("\n=== CADASTRO DE BEBIDAS ===")
        print("1 - Cadastrar bebida")
        print("2 - Listar bebidas")
        print("3 - Buscar bebida")
        print("4 - Vender bebida")
        print("5 - Valor total do estoque")
        print("6 - Remover bebida")
        print("0 - Sair")
        opcao = input("Escolha: ").strip()

        if opcao == "1":
            nome = input("Nome: ")
            preco = ler_numero("Preço (R$): ", float)
            qtd = ler_numero("Quantidade: ", int)
            if preco is None or qtd is None:
                print("Valor numérico inválido.")
            else:
                print(cadastrar_bebida(nome, preco, qtd)[1])
        elif opcao == "2":
            lista = listar_bebidas()
            if not lista:
                print("Nenhuma bebida cadastrada.")
            for b in lista:
                print(f"- {b['nome']} | R$ {b['preco']:.2f} | {b['quantidade']} un.")
        elif opcao == "3":
            b = buscar_bebida(input("Nome: "))
            if b:
                print(f"{b['nome']} | R$ {b['preco']:.2f} | {b['quantidade']} un.")
            else:
                print("Bebida não encontrada.")
        elif opcao == "4":
            nome = input("Nome: ")
            qtd = ler_numero("Quantidade: ", int)
            if qtd is None:
                print("Valor numérico inválido.")
            else:
                print(vender_bebida(nome, qtd)[1])
        elif opcao == "5":
            print(f"Valor total do estoque: R$ {calcular_valor_estoque():.2f}")
        elif opcao == "6":
            print(remover_bebida(input("Nome: "))[1])
        elif opcao == "0":
            print("Encerrando...")
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()