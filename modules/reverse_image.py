import webbrowser
from colorama import Fore, Style, init

init()

# Colores para consistencia
R = Fore.RED
G = Fore.GREEN
W = Style.BRIGHT + Fore.WHITE
CY = Fore.CYAN
RESET = Style.RESET_ALL

def run():
    print(f"\n{R}--- Advanced Reverse Image Search ---")
    
    # Pedir la URL de la imagen (más rápido para automatizar que un archivo local)
    image_url = input(f"\n{W}Paste the image URL to search (or Enter to go back): {RESET}").strip()
    
    if not image_url:
        return

    print(f"\n{G}[+] Choose the search engine:")
    print(f"{W}1.{RESET} Google Images (General)")
    print(f"{W}2.{RESET} Yandex (Best for faces/locations)")
    print(f"{W}3.{RESET} Bing Visual Search (High precision)")
    print(f"{W}4.{RESET} All of them (Combined analysis)")
    
    choice = input(f"\n{W}Choice: {RESET}").strip()

    # URLs de búsqueda parametrizadas
    engines = {
        "1": f"https://www.google.com/searchbyimage?image_url={image_url}",
        "2": f"https://yandex.com/images/search?rpt=imageview&url={image_url}",
        "3": f"https://www.bing.com/images/searchbyimage?cbir=sbi&imgurl={image_url}",
    }

    if choice == "4":
        print(f"{G}[*] Opening all engines in your browser...")
        for url in engines.values():
            webbrowser.open(url)
    elif choice in engines:
        print(f"{G}[*] Opening {choice}...")
        webbrowser.open(engines[choice])
    else:
        print(f"{R}[!] Invalid option.")

    input(f"\n{R}Press Enter to return to menu")
