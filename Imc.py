print('Calcula tu IMC')
print('Indice de masa corporal')

masa = float(input('ingresa tu peso en Kilogramos: '))
altura = float(input('ingresa tu altura: '))

altura = altura / 100

IMC =  masa / (altura ** 2)
print(f'Tu indice de masa corporal es: ',IMC)
s