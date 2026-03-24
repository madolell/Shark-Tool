from modules.breach_sources.xposedornot import check as xon_check
from concurrent.futures import ThreadPoolExecutor
from colorama import Fore, Style, init
from core.results import add_breach

init()

R = Fore.RED
W = Style.BRIGHT + Fore.WHITE
RESET = Style.RESET_ALL

def run():

    email = input("Email to check for breaches: ")

    print("\nChecking breach databases...\n")

    results = []

    results.extend(xon_check(email))

    if not results:

        print("No breaches found")

    else:

        print(f"{R}Breaches found: {W}{len(results)}{RESET}\n")

        for breach in results:
            add_breach(
                breach.get("breach"),
                breach.get("domain"),
                breach.get("records"),
                breach.get("date")
            )

            print(f"{R}Source: {W}{breach['source']}{RESET}")
            print(f"{R}Breach: {W}{breach['breach']}{RESET}")
            print(f"{R}Domain: {W}{breach['domain']}{RESET}")
            print(f"{R}Industry: {W}{breach['industry']}{RESET}")
            print(f"{R}Date: {W}{breach['date']}{RESET}")
            print(f"{R}Records leaked: {W}{breach['records']}{RESET}")
            print(f"{R}Password Risk: {W}{breach['password_risk']}{RESET}")
            print(f"{R}Verified: {W}{breach['verified']}{RESET}")
            print(f"{R}Searchable: {W}{breach['searchable']}{RESET}")

            print(f"\n{R}Exposed Data:{RESET}")

            data_types = breach["xposed_data"].split(";")

            for d in data_types:
                print(f"{W}- {d.strip()}{RESET}")

            print(f"\n{R}Details:{RESET}")
            print(f"{W}{breach['details']}{RESET}")

            print(f"\n{R}--------------------------------{RESET}\n")

    input(f"{R}Press Enter to return to menu{RESET}")
