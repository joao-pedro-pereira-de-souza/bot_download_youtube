import os
from downloads.save_dir import SalveDir

class YoutubeMP4Service: 

    def download_video_canal(self):

        try:
            canal = input("Digite a url do canal: ")
            if not canal:
                print("URL do canal não pode ser vazia.")
           

            amount = input("Quantos vídeos deseja baixar?: ")
            if not amount.isdigit() or int(amount) <= 0:
                print("Quantidade inválida, deve ser um número positivo.")
                return
            order = input("Qual a ordem de download? (1 - mais recente, 2 - mais antigo): ")
            if order not in ['1', '2']:
                print("Ordem inválida, escolha 1 ou 2.")
                return
            
            dir_save = SalveDir.get_diretorio(self=None)
            
            if not dir_save:
                output_dir = input("Digite o diretório de saída (padrão é o atual): ") or '.'
                if not os.path.isdir(output_dir):
                    print("Diretório de saída inválido.")
                    return
            else: 
                output_dir = dir_save

            print(f"Baixando {amount} vídeos do canal {canal} na ordem {order}...")
            name_canal = canal.split('@')[1]

            if not name_canal:
                print("Nome do canal não encontrado na URL.")
                return
            
            full_output = os.path.join(output_dir, name_canal)
            os.makedirs(full_output, exist_ok=True)
            print(f"Os vídeos serão salvos em: {full_output}")

            script = (
                    f"yt-dlp "
                    # f"-f \"bestvideo[height<=720]+bestaudio/best[height<=720]\" "
                    f"-o \"{full_output}/%(title)s.%(ext)s\" "
                    f"--max-downloads {amount} "
                    f"--no-post-overwrites "
                    f"\"{canal}\""
            )

            os.system(script)
        except Exception as e:
            print(f"Ocorreu um erro ao processar o canal: {e}")
    
    def download_playlist(self):

        try:
            url = input("Digite a url da playlist: ")
            if not url:
                print("URL da playlist não pode ser vazia.")
           
            dir_save = SalveDir.get_diretorio(self=None)
            
            if not dir_save:
                output_dir = input("Digite o diretório de saída (padrão é o atual): ") or '.'
                if not os.path.isdir(output_dir):
                    print("Diretório de saída inválido.")
                    return
            else: 
                output_dir = dir_save

            nome_playlist = input("Digite o nome da playlist: ") 

            if not nome_playlist:
                print("Nome da playlist não encontrado.")
                return
            
            full_output = os.path.join(output_dir, nome_playlist)
            os.makedirs(full_output, exist_ok=True)
            print(f"Os vídeos serão salvos em: {full_output}")

            script = (
                    f"yt-dlp "
                    f"-o \"{full_output}/%(title)s.%(ext)s\" "
                    # f" --write-thumbnail --embed-metadata --embed-thumbnail "
                    f"--no-post-overwrites "
                    f"--merge-output-format mp4 "
                    f"\"{url}\""
            )

            os.system(script)
        except Exception as e:
            print(f"Ocorreu um erro ao baixar a playlist: {e}")

    def download_single(self):
        folder_save_default = 'videos_single' 
        try:
            url = input("Digite a url : ")
            if not url:
                print("URL não pode ser vazia.")
           
            dir_save = SalveDir.get_diretorio(self=None)
            
            if not dir_save:
                output_dir = input("Digite o diretório de saída (padrão é o atual): ") or '.'
                if not os.path.isdir(output_dir):
                    print("Diretório de saída inválido.")
                    return
            else: 
                output_dir = dir_save
  
            full_output = os.path.join(output_dir, folder_save_default)
            os.makedirs(full_output, exist_ok=True)
            print(f"Os vídeos serão salvos em: {full_output}")

            script = (
                    f"yt-dlp "
                    f"-o \"{full_output}/%(title)s.%(ext)s\" "
                    f"--embed-metadata --embed-thumbnail "
                    f"--no-post-overwrites "
                    f"--merge-output-format mp4 "
                    f"\"{url}\""
            )

            os.system(script)
        except Exception as e:
            print(f"Ocorreu um erro ao baixar o vídeo: {e}")
