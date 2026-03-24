import subprocess
from colorama import Fore, Style, init
from core.results import add_email

init()

R = Fore.RED
G = Fore.GREEN
W = Style.BRIGHT + Fore.WHITE
RESET = Style.RESET_ALL


def run():

    email = input(f"{R}Enter Email to hunt: {RESET}").strip()

    if not email:
        return

    print(f"\n{G}[+] Running Holehe...{RESET}\n")

    try:

        result = subprocess.run(
            ["holehe", email],
            capture_output=True,
            text=True
        )

        output = result.stdout.splitlines()

        found = 0

        for line in output:

            if line.startswith("[+] ") and "." in line:

                service = line.replace("[+] ", "").strip()

                print(f"{W}{line}{RESET}")
                found += 1

                # Guardar
                add_email(service)

        print(f"\n{R}Accounts found: {W}{found}{RESET}")

    except Exception as e:
        print(f"{R}[!] Error running Holehe: {e}")

    input(f"\n{R}Press Enter to return to menu{RESET}")
