"""Testes de unidade - Software A (Cadastro de Bebidas)
Executar: python teste_unidade.py   (o arquivo software_a.py deve estar na mesma pasta)
"""
import software_a as s


def novo():
    s.bebidas.clear()


def ct_u01():  # RA2: preço negativo
    novo()
    ok, _ = s.cadastrar_bebida("Suco", -5, 10)
    assert ok is False and s.listar_bebidas() == []


def ct_u02():  # RA2, limite: preço zero
    novo()
    ok, _ = s.cadastrar_bebida("Suco", 0, 10)
    assert ok is False and s.listar_bebidas() == []


def ct_u03():  # RA2: nome vazio / só espaços
    novo()
    assert s.cadastrar_bebida("   ", 5, 10)[0] is False


def ct_u04():  # RA2, limite: quantidade negativa
    novo()
    assert s.cadastrar_bebida("Suco", 5, -1)[0] is False


def ct_u05():  # RA1, limite: quantidade zero é aceita
    novo()
    assert s.cadastrar_bebida("Suco", 5, 0)[0] is True


def ct_u06():  # RA3: nome repetido, sem diferenciar maiúsculas
    novo()
    s.cadastrar_bebida("Cerveja", 6, 20)
    ok, _ = s.cadastrar_bebida("CERVEJA", 7, 5)
    assert ok is False and len(s.listar_bebidas()) == 1


def ct_u07():  # RA5: venda válida reduz o estoque
    novo()
    s.cadastrar_bebida("Suco", 6.0, 10)
    ok, _ = s.vender_bebida("Suco", 3)
    assert ok is True and s.buscar_bebida("Suco")["quantidade"] == 7


def ct_u08():  # RA5, limite: quantidade 0 e negativa recusadas
    novo()
    s.cadastrar_bebida("Suco", 6.0, 10)
    assert s.vender_bebida("Suco", 0)[0] is False
    assert s.vender_bebida("Suco", -2)[0] is False
    assert s.buscar_bebida("Suco")["quantidade"] == 10


def ct_u09():  # RA5, limite: vender 11 de 10 falha; vender 10 de 10 funciona
    novo()
    s.cadastrar_bebida("Suco", 6.0, 10)
    assert s.vender_bebida("Suco", 11)[0] is False
    assert s.vender_bebida("Suco", 10)[0] is True
    assert s.buscar_bebida("Suco")["quantidade"] == 0


def ct_u10():  # RA6: valor do estoque com 2 bebidas
    novo()
    s.cadastrar_bebida("Cerveja", 6.0, 20)
    s.cadastrar_bebida("Suco", 4.5, 10)
    assert s.calcular_valor_estoque() == 165.0


def ct_u11():  # RA6, limite: estoque vazio
    novo()
    assert s.calcular_valor_estoque() == 0


def ct_u12():  # RA7: remover existente e inexistente
    novo()
    s.cadastrar_bebida("Suco", 4.5, 10)
    assert s.remover_bebida("Suco")[0] is True and s.buscar_bebida("Suco") is None
    assert s.remover_bebida("Suco")[0] is False


def ct_u13():  # RA2: preço inválido "nan" (não é número válido) deve ser recusado
    novo()
    ok, _ = s.cadastrar_bebida("Suco Nan", float("nan"), 10)
    assert ok is False and s.listar_bebidas() == []


if __name__ == "__main__":
    testes = [f for n, f in sorted(globals().items()) if n.startswith("ct_u")]
    aprovados = 0
    for t in testes:
        try:
            t()
            print(f"{t.__name__.upper()}: APROVADO")
            aprovados += 1
        except AssertionError:
            print(f"{t.__name__.upper()}: REPROVADO")
    print(f"\nTotal: {len(testes)} | Aprovados: {aprovados} | Reprovados: {len(testes) - aprovados}")