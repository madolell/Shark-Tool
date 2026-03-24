import subprocess
import os
import shutil
import readline  # Permite el autocompletado con TAB
from colorama import Fore, Style, init
from core.results import add_metadata
init()

R = Fore.RED
G = Fore.GREEN
W = Style.BRIGHT + Fore.WHITE
CY = Fore.CYAN
RESET = Style.RESET_ALL

def path_completer(text, state):
    """Logic for TAB autocompletion in the terminal."""
    line = readline.get_line_buffer().split()
    # Expndir ~ hacia el directorio home
    expanded_text = os.path.expanduser(text)
    dirname = os.path.dirname(expanded_text)
    basename = os.path.basename(expanded_text)

    if not dirname:
        dirname = "." 
    try:
        items = os.listdir(dirname)
        matches = [os.path.join(dirname, f) for f in items if f.startswith(basename)]
        return matches[state]
    except Exception:
        return None

def setup_autocomplete():
    """Initializes the readline library for path completion."""
    readline.set_completer_delims(' \t\n;')
    if 'libedit' in readline.__doc__: # Configuración específica para compatibilidad con libedit
        readline.parse_and_bind("bind ^I rl_complete")
    else:
        readline.parse_and_bind("tab: complete")
    readline.set_completer(path_completer)

def check_dependencies():
    """Checks if exiftool is installed."""
    if shutil.which("exiftool") is None:
        print(f"\n{R}[!] ERROR: 'exiftool' is not installed.")
        print(f"{CY}[i] Install it with: {W}sudo apt install exiftool")
        return False
    return True

def run():
    if not check_dependencies():
        input(f"\n{R}Press Enter to return to menu")
        return

    # Activar TAB autocompletado
    setup_autocomplete()

    while True:
        print(f"\n{R}Enter image path (Use {W}TAB{RESET}{R} to autocomplete or {W}Enter{RESET}{R} to go back):")
        try:
            # El input ahora hace soporte con TAB
            user_input = input(f"\n{W}Path: {RESET}").strip()
            if not user_input:
                return

            # Limpieza de comillas y expansión de rutas de usuario
            path = user_input.replace("'", "").replace('"', "")
            full_path = os.path.abspath(os.path.expanduser(path))

            if os.path.isfile(full_path):
                path = full_path
                break
            else:
                print(f"{R}[!] Error: File not found. Please try again.")
        except EOFError:
            return

    print(f"\n{G}[+] Extracting metadata from: {W}{os.path.basename(path)}...{RESET}\n")

    try:
        result = subprocess.run(
            ["exiftool", path],
            capture_output=True,
            text=True,
            timeout=15
        )

        if result.returncode != 0:
            print(f"{R}[!] Exiftool Error: {result.stderr}")
        else:
            lines = result.stdout.splitlines()

            important_keys = [
                "Make",             # Marca de la cámara/móvil
                "Model",            # Modelo específico
                "DateTimeOriginal", # Fecha/hora real de la captura
                "Create Date",      # Fecha de creación del archivo digital
                "Modify Date",      # Indica si se editó posteriormente
                "GPS Latitude",     # Latitud
                "GPS Longitude",    # Longitud
                "GPS Position",     # Coordenadas combinadas
                "Software",         # Software de edición (Photoshop, GIMP, etc.)
                "Artist",           # Nombre del autor (si está configurado en la cámara)
                "SerialNumber",     # Identificador único de la cámara física
                "OwnerName",        # Nombre del dueño registrado en el dispositivo
                "UserComment",      # A veces contiene metadatos de apps de terceros
                "Copyright"         # Información legal o redes sociales del autor
            ]
            metadata_dict = {}

            for line in lines:
                if ":" in line:
                    key, value = line.split(":", 1)

                    key = key.strip()
                    value = value.strip()

                    if key in important_keys:
                       metadata_dict[key] = value

                    print(f"{R}{key:<25}: {W}{value}{RESET}")
                else:
                    print(f"{W}{line}{RESET}")
            if metadata_dict:
                add_metadata(metadata_dict)

    except Exception as e:
        print(f"{R}[!] Unexpected error: {e}")

    input(f"\n{R}Press Enter to return to menu")
