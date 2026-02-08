import os
import subprocess
import time
import sys
import colorama

from colorama import Fore, Back, Style, init
from bot import nukebot
from bot import banall
from dotenv import load_dotenv
#fim do import



#----- funções -----
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def bot_nuke():
    """Executa o bot nuke."""
    clear()
    print("Iniciando o BOT NUKE...\n")
    nukebot.acc()

def ban_all_users():
    """Executa o ban all users."""
    clear()
    print("Iniciando BANALL USER...\n")
    banall.acc()
#fim das funções



#----- configurações -----
LOGO = f"""{Fore.RED}
                    ▓█████▄  ▄▄▄      ██▀███   ██ ▄█▀     █    ██  ██▀███   █    ██  ███▄ ▄███▓ ▄▄▄
                    ▒██▀ ██▌▒████▄   ▓██ ▒ ██▒ ██▄█▒      ██  ▓██▒▓██ ▒ ██▒ ██  ▓██▒▓██▒▀█▀ ██▒▒████▄
                    ░██   █▌▒██  ▀█▄ ▓██ ░▄█ ▒▓███▄░     ▓██  ▒██░▓██ ░▄█ ▒▓██  ▒██░▓██    ▓██░▒██  ▀█▄
                    ░▓█▄   ▌░██▄▄▄▄██▒██▀▀█▄  ▓██ █▄     ▓▓█  ░██░▒██▀▀█▄  ▓▓█  ░██░▒██    ▒██ ░██▄▄▄▄██
                    ░▒████▓ ▒▓█   ▓██░██▓ ▒██▒▒██▒ █▄    ▒▒█████▓ ░██▓ ▒██▒▒▒█████▓ ▒██▒   ░██▒▒▓█   ▓██
                    ▒▒▓  ▒ ░▒▒   ▓▒█░ ▒▓ ░▒▓░▒ ▒▒ ▓▒    ░▒▓▒ ▒ ▒ ░ ▒▓ ░▒▓░░▒▓▒ ▒ ▒ ░ ▒░   ░  ░░▒▒   ▓▒█
                    ░ ▒  ▒ ░ ░   ▒▒   ░▒ ░ ▒ ░ ░▒ ▒░    ░░▒░ ░ ░   ░▒ ░ ▒ ░░▒░ ░ ░ ░  ░      ░░ ░   ▒▒
                     ░ ░  ░   ░   ▒    ░░   ░ ░ ░░ ░      ░░░ ░ ░   ░░   ░  ░░░ ░ ░ ░      ░     ░   ▒
                     ░          ░     ░     ░  ░          ░        ░        ░            ░         ░
"""
menu1 = f""" 
┌─ {Style.RESET_ALL}{Fore.RED}Creator: olho_zero{Style.DIM}{Fore.RED}  ─────────┐
├─ DARK URUMA ┌─────────────────┐    
└─┬───────────┤    BOT NUKE     |
  │           └─────────────────┘
  ├─ [{Style.RESET_ALL}{Fore.RED}1{Style.DIM}{Fore.RED}] {Style.RESET_ALL}Iniciar BOT NUKE
  {Style.DIM}{Fore.RED}├─ [{Style.RESET_ALL}{Fore.RED}2{Style.DIM}{Fore.RED}] {Style.RESET_ALL}Iniciar BANALL USER
  {Style.DIM}{Fore.RED}├─ [{Style.RESET_ALL}{Fore.RED}3{Style.DIM}{Fore.RED}] {Style.RESET_ALL}Sair
  {Style.DIM}{Fore.RED}└─────────────────────────────┘
  {Style.RESET_ALL}
"""
#fim das configurações


while True:
    print(LOGO)
    print(f"{Style.DIM}{Fore.RED}")
    print(menu1)
    escolhas = input(f"{Fore.RED}Escolha uma opção: ")
    if escolhas == "1":
        bot_nuke()
        input("\nPressione Enter para voltar ao menu...")
    elif escolhas == "2":
        ban_all_users()
        input("\nPressione Enter para voltar ao menu...")
    elif escolhas == "3":
        clear()
        print("Encerrando...")
        sys.exit()
        break
    else:
        print("Opção inválida! Tente novamente.")
        time.sleep(2)