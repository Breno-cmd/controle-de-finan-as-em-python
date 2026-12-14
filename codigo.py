saldo = 0.0
total_receitas = 0.0
total_despesas = 0.0
historico = []
while True:
    print('=== Sistema Bancário ===')
    print('1 - registrar receita')
    print('2 - registrar despesa')
    print('3 - consultar saldo')
    print('4 - ver historico')
    print('5 - Relatorios financeiros')
    print('6 - sair')
    opcao = input('Escolha uma opção: ')
    if opcao == '1':
        valor = float(input('valor da receita:'))
        if valor <= 0:
            print('Valor inválido. A receita deve ser maior que zero.')
        else:
            saldo += valor
            total_receitas += valor
            historico.append(f'Receita: + {valor:.2f}')
            print(f'Receita de {valor:.2f} registrada com sucesso.')
    elif opcao == '2':
        valor = float(input('valor da despesa:'))
        if valor <= 0:
            print('valor invalido:')
        else:
            saldo -= valor
            total_despesas += valor
            historico.append(f'despesa: - {valor:.2f}')
            print(f'Despesa de {valor:.2f} registrada com sucesso.')
    elif opcao == '3':
        print(f'Saldo atual: {saldo:.2f}')
    elif opcao == '4':
        print('=== Histórico de Transações ===')
        if historico == 0:
            print('Nenhuma transação registrada.')
        else:
            for trasacao in historico:
                print(trasacao)
    elif opcao == '5':
        print(' ===== RELATORIOS FINANCEIROS =====')
        print(f'Total de Receitas: {total_receitas:.2f}')
        print(f'total de despesas: {total_desepesas:.2f}')
        print(f'saldo atual: {saldo:.2f}')
    elif opcao == '6':
        print('Saindo do sistema bancário.')
        break
