import os
from time import sleep

#cardapio
cardapio = {
    'Espresso': ['café', 'café', 'café'],
    'Leite Quente': ['leite', 'leite', 'leite'],
    'Chocolate Cremoso': ['chocolate', 'chocolate', 'chocolate'],
    'Mocaccino': ['café', 'leite', 'chocolate'],
    'Café com Leite': ['café', 'leite', 'leite'],
    'Chocolate Quente': ['chocolate', 'leite', 'leite'],
    'Latte Forte': ['café', 'café', 'leite'],
    'Café Chocolatado': ['café', 'café', 'chocolate'],
    'Choco Espresso': ['café', 'chocolate', 'chocolate'],
}

def limpar():
    os.system('cls')

#linha para separar
def lin():
    print('-=' * 15)

#linha maior para separar
def linG():
    print('-=' * 30)

#menu principal
def menu():
    lin()
    print('\t   BALCÃO')
    lin()
    print('[1] Cardápio')
    print('[2] Preparar Bebida')
    print('[3] Fechar')
    lin()

#verifica se a opcao escolhida existe
def verif_op():
    while True:
        try:
            op = int(input('Escolha uma opção: '))
            if op in (1, 2, 3):
                break
            else:
                print('Ops! Opção inexistente! Tente novamente...')
        except(ValueError):
            print('Ops! Opção inexistente! Tente novamente...')
    return op

#menu cardapio
def menu_cardapio():
    linG()
    print('\t\t\t CARDÁPIO')
    linG()
    for bebida, receita in cardapio.items():
        print()
        print(f'{bebida}: {' + '.join(receita)}')
    print()
    print('DICA: A ORDEM IMPORTA! DECORE!')

#menu para preparar o café
def maquina_cafe():
    print('-' * 30)
    print('Ingredientes Disponíveis:')
    print('[1] Café')
    print('[2] Leite')
    print('[3] Chocolate')
    print('-' * 30)

#verifica se o ingrediente escolhido existe
ingr_selec = []
def valid_ingr(msg):
    while True:
        try:
            num = int(input(msg))
            if num == 1:
                print('Café selecionado!')
                lin()
                ingr_selec.append('café')
                num = 'café'
                break
            elif num == 2:
                print('Leite selecionado!')
                lin()
                ingr_selec.append('leite')
                num = 'leite'
                break
            elif num == 3:
                print('Chocolate selecionado!')
                lin()
                ingr_selec.append('chocolate')
                num = 'chocolate'
                break
            else:
                print('Ops! Opção inexistente! Tente novamente...')
        except(ValueError):
            print('Ops! Opção inexistente! Tente novamente...')
    return num

#verifica a bebida escolhida
def verif_bebida():
    print(f'Ingredientes selecionados: {ingr_selec}')
    for bebida, receita in cardapio.items():
        if ingr_selec == receita:
            print(f'Bebida escolhida: {bebida}')
            return bebida
    print('Nenhuma bebida encontrada com essa combinação.')
    return None
