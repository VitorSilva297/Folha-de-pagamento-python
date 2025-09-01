def calculo_inss(salario_bruto):
    """
    Calcula o desconto do INSS com base no salário bruto (alíquota única por faixa).
    """
    if salario_bruto <= 1412.00:      # Faixa 1
        desconto = salario_bruto * 0.075
    elif salario_bruto <= 2666.68:    # Faixa 2
        desconto = salario_bruto * 0.09
    elif salario_bruto <= 4000.03:    # Faixa 3
        desconto = salario_bruto * 0.12
    else:                             # Faixa 4
        desconto = salario_bruto * 0.14
    return round(desconto, 2)

def calculo_ir(salario_bruto):
    """
    Calcula o IR sobre o salário bruto (modelo simples por faixa).
    """
    if salario_bruto <= 2259.20:
        desconto = 0.0
    elif salario_bruto <= 2826.66:
        desconto = salario_bruto * 0.075
    elif salario_bruto <= 3751.05:
        desconto = salario_bruto * 0.15
    elif salario_bruto <= 4664.68:
        desconto = salario_bruto * 0.225
    else:
        desconto = salario_bruto * 0.275
    return round(desconto, 2)

def mostrar_menu():
    print("\n==== MENU ====")
    print("1 - Cadastrar funcionário")
    print("2 - Excluir funcionário (por CPF)")
    print("3 - Alterar dados (por CPF)")
    print("4 - Listar funcionários")
    print("5 - Sair")

funcionarios = []

while True:
    mostrar_menu()
    try:
        opcao = int(input("Digite a opção: "))
    except ValueError:
        print("Opção inválida.")
        continue

    if opcao == 1:
        nome = input("Nome do funcionário: ")
        cpf = input("CPF: ")
        profissao = input("Profissão: ")
        try:
            valor_h = float(input("Valor da hora: "))
            horas_t = float(input("Quantidade de horas trabalhadas no mês: "))
        except ValueError:
            print("Valor de hora/horas inválido(s).")
            continue

        salario_bruto = round(valor_h * horas_t, 2)
        desconto_inss = calculo_inss(salario_bruto)
        desconto_ir = calculo_ir(salario_bruto)
        salario_liquido = round(salario_bruto - desconto_inss - desconto_ir, 2)

        print(f"Salário Bruto: {salario_bruto}")
        print(f"Desconto INSS: {desconto_inss}")
        print(f"Desconto IR: {desconto_ir}")
        print(f"Salário Líquido: {salario_liquido}")

        novo_func = {
            "nome": nome,
            "cpf": cpf,                  # chave em minúsculo
            "profissao": profissao,
            "valor_hora": valor_h,
            "horas_trabalhadas": horas_t,
            "salario_bruto": salario_bruto,
            "inss": desconto_inss,
            "ir": desconto_ir,
            "salario_liquido": salario_liquido
        }
        funcionarios.append(novo_func)
        print("Funcionário cadastrado com sucesso!")

    elif opcao == 2:
        cpf_remover = input("Digite o CPF do funcionário para remover: ")
        removido = False
        for f in funcionarios:
            if f["cpf"] == cpf_remover:   # usa a mesma chave 'cpf'
                funcionarios.remove(f)
                removido = True
                print("Funcionário removido com sucesso!")
                break
        if not removido:
            print("Funcionário não encontrado!")

    elif opcao == 3:
        cpf_alterar = input("Digite o CPF do funcionário para alterar: ")
        encontrado = False
        for f in funcionarios:
            if f["cpf"] == cpf_alterar:
                encontrado = True
                print("Deixe em branco para manter o valor atual.")
                novo_nome = input(f"Nome ({f['nome']}): ").strip() or f['nome']
                nova_prof = input(f"Profissão ({f['profissao']}): ").strip() or f['profissao']
                valor_h_str = input(f"Valor da hora ({f['valor_hora']}): ").strip()
                horas_t_str = input(f"Horas trabalhadas ({f['horas_trabalhadas']}): ").strip()

                valor_h = f['valor_hora'] if valor_h_str == "" else float(valor_h_str)
                horas_t = f['horas_trabalhadas'] if horas_t_str == "" else float(horas_t_str)

                salario_bruto = round(valor_h * horas_t, 2)
                desconto_inss = calculo_inss(salario_bruto)
                desconto_ir = calculo_ir(salario_bruto)
                salario_liquido = round(salario_bruto - desconto_inss - desconto_ir, 2)

                f.update({
                    "nome": novo_nome,
                    "profissao": nova_prof,
                    "valor_hora": valor_h,
                    "horas_trabalhadas": horas_t,
                    "salario_bruto": salario_bruto,
                    "inss": desconto_inss,
                    "ir": desconto_ir,
                    "salario_liquido": salario_liquido
                })
                print("Dados alterados com sucesso!")
                break
        if not encontrado:
            print("Funcionário não encontrado!")

    elif opcao == 4:
        if not funcionarios:
            print("Nenhum funcionário cadastrado.")
        else:
            print("\n=== LISTA DE FUNCIONÁRIOS ===")
            for f in funcionarios:
                print(f"- {f['nome']} | CPF: {f['cpf']} | {f['profissao']} | Bruto: {f['salario_bruto']} | INSS: {f['inss']} | IR: {f['ir']} | Líquido: {f['salario_liquido']}")

    elif opcao == 5:
        print("Encerrando...")
        break
    else:
        print("Opção inválida.")
