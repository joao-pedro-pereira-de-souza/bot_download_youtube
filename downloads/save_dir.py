
import os
class SalveDir:

    def save_directory(self):
        try:
            output_dir = input("Digite o diretório de saída (padrão é o atual): ") or '.'
            if not os.path.isdir(output_dir):
                print("Diretório de saída inválido.")
                return
            print(f"Diretório de saída definido como: {output_dir}")
            # Aqui você pode adicionar lógica para salvar o diretório em um arquivo ou configuração, se necessário.

            # Exemplo de como salvar o diretório em um arquivo
            with open("save_dir.txt", 'w') as f:
                f.write(output_dir) 
        except Exception as e:
            print(f"Ocorreu um erro ao definir o diretório: {e}")

    def get_diretorio(self):
        path_folder = "save_dir.txt"
        if not os.path.exists(path_folder):
            print(f"Arquivo de configuração '{path_folder}' não encontrado.")
            return None

        try:
            with open(path_folder, 'r') as f:
                diretorio = f.read().strip()
                if diretorio:
                    return diretorio
                else:
                    print(f"Arquivo de configuração '{path_folder}' está vazio.")
                    return None
        except IOError as e:
            print(f"Erro ao ler o diretório de '{path_folder}': {e}")
            return None