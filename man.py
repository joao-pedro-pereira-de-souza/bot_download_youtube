import os 
from cases.options import OptonsSelector
from downloads.save_dir import SalveDir


options = [
    {
        "title": '1 - BAIXAR MP4', 
        "handler": OptonsSelector.select_01 
    },
    {
        "title": '2 - Salvar diretorio',
        "handler": SalveDir.save_directory
    },
     {
        "title": '3 - ver diretorio',
        "handler": SalveDir.get_diretorio
    },
    {
        "title": '4 - SAIR',
        "handler": lambda: os.system('cls')
    }
]

while True:
    for option in options:
        print(option["title"])

    selected_option = int(input("Escolha uma opção: "))

    if(options[selected_option - 1].get('title') == '4 - SAIR'):
        options[selected_option - 1].get('handler')()
        break
    else:

        print(options[selected_option - 1])
        handler = options[selected_option - 1].get('handler')
        handler(self=None)