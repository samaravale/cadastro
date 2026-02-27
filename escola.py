while True:
    nome=input("qual o seu nome ?")
    print("prazer em te conhecer,{}!".format(nome))
    idade=int(input("quantos anos voce tem?"))
    if idade>18:
        print(F'{nome},parabens!esta matriculado')
    else:
        print(f'{nome},nao foi dessa vez:')
        resposta=input('deseja inserir outro aluno?(sim/nao)?')
        if resposta != 'sim':
            print('encerrendo o programa!!')
            break
        