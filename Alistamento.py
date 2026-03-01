from datetime import datetime

ano_de_nascimento = int(input('Digite seu ano de nascimento: '))
idade = datetime.today().year - ano_de_nascimento
tempo_restante = 18 - idade
anos = abs(tempo_restante)
if idade == 18:
    print(f'Você tem {idade} anos e ja pode se alistar! ')
elif idade > 18:
    print(f'Você tem {idade} anos e ja passou {anos} anos da hora de se alistar!')
else:
    print(f'Você tem {idade} anos e ainda falta {anos} anos para se alistar!')





















