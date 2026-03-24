import requests
import json
from colorama import Fore, Style, init
from concurrent.futures import ThreadPoolExecutor
from core.results import add_username

init()

R = Fore.RED
G = Fore.GREEN
W = Style.BRIGHT + Fore.WHITE
RESET = Style.RESET_ALL


def check_site(site, data, username):

    url = data["url"].format(username)

    try:

        r = requests.get(url, timeout=5)

        if data["errorType"] == "status_code":
            if r.status_code == 200:
                return {"site": site, "url": url}

        elif data["errorType"] == "message":
            if not any(msg in r.text for msg in data["errorMsg"]):
                return {"site": site, "url": url}

    except:
        pass

    return None


def run():

    username = input("Username: ")

    with open("data/data.json") as f:
        sites = json.load(f)

    results = []

    with ThreadPoolExecutor(max_workers=30) as executor:

        futures = [
            executor.submit(check_site, site, data, username)
            for site, data in sites.items()
            if site != "$schema"
        ]

        for future in futures:

            result = future.result()

            if result:

                results.append(result)

                add_username(result["site"], result["url"])

                print(f"{R}[{W}+{RESET}{R}] {result['site']} -> {W}{result['url']}{RESET}")

    if not results:
        print("No profiles found")

    input(f"\n{R}Press Enter to return to menu{RESET}")
