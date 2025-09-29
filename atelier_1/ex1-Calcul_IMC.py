def message_imc(imc: float) -> str:
    imc_step = [16.5, 18.5, 25, 30, 35, 40]
    imc_msg = ['dénutrtition ou famine', 'maigreur', 'corpulence normale',
               'surpoids', 'obésité modérée', 'obésité sévère']
    msg = ""
    i = 0

    if (imc > imc_step[-1]):
        msg = "Obésité morbide"

    else :
        while (imc >= imc_step[i] and i < (len(imc_step) - 1)):
            i += 1
        if i < len(imc_msg):
            msg = imc_msg[i]

    return (msg)

print(message_imc(43))

