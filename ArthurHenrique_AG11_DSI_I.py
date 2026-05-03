#Primeiro commit do projeto de controle de niveis de agua
#Sistema de Controle de Niveis de Agua
from colorama import Fore, Style 

#Lista com Mensagens de Alerta
niveis = [
    "Muito Baixo - CRÍTICO!",
    "Baixo - ATENÇÃO!",
    "Médio - NORMAL",
    "Alto - ELEVADO",
    "Muito Alto - CHEIO!"
]

# Função para definir a cor conforme o nível
def definir_cor(nivel):
    if nivel == 1:
        return Fore.RED
    elif nivel == 2:
        return Fore.YELLOW
    elif nivel == 3:
        return Fore.GREEN
    elif nivel == 4:
        return Fore.CYAN
    elif nivel == 5:
        return Fore.BLUE
    else:
        return Fore.WHITE

# Simulação do monitoramento
for i in range(len(niveis)):
    nivel_atual = i + 1
    mensagem = niveis[i]
    cor = definir_cor(nivel_atual)

    print(cor + f"Nível {nivel_atual}: {mensagem}" + Style.RESET_ALL)
    