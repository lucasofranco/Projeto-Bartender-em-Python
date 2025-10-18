from classes import *
from time import sleep

limpar()
while True:
    menu()
    op = verif_op()
    limpar()

    if op == 1:
        menu_cardapio()
        sleep(5)
        limpar()

    elif op == 2:
        maquina_cafe()
        ingr1 = valid_ingr('1. Ingrediente: ')
        ingr2 = valid_ingr('2. Ingrediente: ')
        ingr3 = valid_ingr('3. Ingrediente: ') 

        sleep(2)
        print('Preparando a bebida!')
        sleep(2)
        print(f'Esquentando o {ingr1}!')
        sleep(2)
        print(f'Acrescentando o {ingr2}!')
        sleep(2)
        print(f'Derramando o {ingr3}!')
        sleep(2)
        print(f'Bebida pronta!')

        lin()
        verif_bebida()
        break

    elif op == 3:
        break

print('Volte sempre que precisar preparar um café! :)')
print('''
       ( (
        ) )
     ........
     |      |]
     \      / 
      `----'
''')