import os


class ExitHandler:
    @staticmethod
    def clear_screen():
        os.system('cls' if os.name == 'nt' else 'clear')

    @staticmethod
    def exit_program():
        ExitHandler.clear_screen()
        print("Saindo do programa...")
        exit(0)