valor_produto = float(input("\nInsira o valor do produto: "))
qtde_produtos = int(input("\nInsira a quantidade de produtos: "))
moeda = input("\nInsira a moeda a ser utilizada (euro, real, dolar): ")
valor_bruto = valor_produto * qtde_produtos

if moeda == 'real':
    valor_bruto = valor_bruto
elif moeda == 'euro':
    valor_bruto = valor_bruto * 5.7
elif moeda == 'dolar':
    valor_bruto = valor_bruto * 5
else:
    print("\nMoeda inválida.")
    exit()

desconto = input("\nDeseja aplicar desconto? (sim ou nao) ")

if desconto == 'sim':
    valor_desconto = float(input("\nQual o valor de desconto em porcentagem a ser aplicado? "))
    valor_bruto = valor_bruto - (valor_bruto * (valor_desconto / 100))
    print(f"\nO valor líquido será de R$ {valor_bruto}")
elif desconto == 'nao':
    acrescimo = input("\nDeseja aplicar um acréscimo? ")
    if acrescimo == 'sim':
        valor_acrescimo = float(input("\nQual o valor de acréscimo em porcentagem a ser aplicado? "))
        valor_bruto = valor_bruto + (valor_bruto * (valor_acrescimo / 100))
        print(f"\nO valor líquido será de R$ {valor_bruto}")
    else:
        print (f"O valor líquido da venda é de R$ {valor_bruto}")
else:
    print("Resposta inválida.")