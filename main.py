num1 = float(input('Digite um numero: '))
operadores = input(' Escolha uma operação: (+ , - , * , /)\n ')
num2 = float(input('Digite o segundo numero: '))

if operadores == '+':
    print (f' O resultado da operação é: {num1 + num2}')
elif operadores == '-':
    print(f'O resultado dessa operação é: {num1 - num2}')
elif operadores == '*': 
    print(f'Seu resultado é: {num1 * num2}')
elif operadores == '/':
    print(f'O resultado é: {num1 / num2}')
else:
    print('Ops, não foi possivel concluir. Utilize somente as operações abaixo: \n(+ , - , * , /)')
