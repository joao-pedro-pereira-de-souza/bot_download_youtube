from downloads.mp4.mp4_services import YoutubeMP4Service
class OptonsSelector:
    """Class representing a person"""
    def select_01(self):
        """Function printing python version."""
        show_ptions = [
            {
                "title": '1 - BAIXAR VIDEOS DE UM CANAL',
                "handler": YoutubeMP4Service.download_video_canal
            },
            {
                "title": '2 - BAIXAR URL',
                "handler": YoutubeMP4Service.download_single
            },
            {
                "title": '3 - BAIXAR URL PLAYLIST',
                "handler": YoutubeMP4Service.download_playlist
            }
        ]

        for option in show_ptions:
            print(option["title"])

        option_selected = int(input("Escolha uma opção: "))

        handler = show_ptions[option_selected - 1].get("handler")
        handler(self)