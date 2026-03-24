import os

from modules.username_search import run as username_module
from modules.email_search import run as email_module
from modules.breach_check import run as breach_module
from modules.reverse_image import run as reverse_module
from modules.metadata import run as metadata_module
from modules.report import run as report_module
from banner import banner

def clear():
    os.system("clear")


modules = {

    "1": {
        "name": "Username Search",
        "function": username_module
    },

    "2": {
        "name": "Email OSINT",
        "function": email_module
    },

    "3": {
        "name": "Breach Check",
        "function": breach_module
    },

    "4": {
        "name": "Reverse Image Search",
        "function": reverse_module
    },

    "5": {
        "name": "Metadata Analysis",
        "function": metadata_module
    },

    "6": {
        "name": "Generate Report",
        "function": report_module
    }

}


def menu():

    clear()

    banner()

    print("Modules:\n")

    for key, module in modules.items():

        print(f"{key} - {module['name']}")

    print("0 - Exit\n")


while True:

    menu()

    choice = input("Select module: ")

    if choice == "0":

        break

    elif choice in modules:

        clear()

        modules[choice]["function"]()

    else:

        print("Invalid option")

        input("Press Enter")
