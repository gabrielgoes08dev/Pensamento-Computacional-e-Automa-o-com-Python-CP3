temperaturas = [[28, 31, 34, 33],
                [25, 27, 29, 28],
                [32, 35, 36, 34],
                [24, 26, 25, 27]]
soma_sala = 0
maior_critico = 0
sala_critica = 0

for sala in temperaturas:
    soma_sala = soma_sala + 1
    print(f"Sala", soma_sala)

    soma_temp_sala = 0
    qnt_graus_crit = 0
    for graus in sala:
        if graus >= 33:
            qnt_graus_crit = qnt_graus_crit + 1
        soma_temp_sala = soma_temp_sala + graus

    media_temp_sala = soma_temp_sala / 4

    if qnt_graus_crit > maior_critico :
        maior_critico = qnt_graus_crit
        sala_critica = soma_sala


    print(f"Média:",media_temp_sala)
    print(f"Registros críticos:",qnt_graus_crit)
    print( )

print(f"Sala com maior risco: Sala", sala_critica)