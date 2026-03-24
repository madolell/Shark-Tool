# core/results.py


global_results = {
    "usernames": [],
    "emails": [],
    "breaches": [],
    "metadata": []
}


def clear_results():
    """Resetea los resultados globales"""
    for key in global_results:
        global_results[key] = []


def add_username(site, url):
    global_results["usernames"].append({
        "site": site,
        "url": url
    })

def add_email(service):
    global_results["emails"].append({
        "service": service
    })

def add_breach(breach, domain, records, date):
    global_results["breaches"].append({
        "breach": breach,
        "domain": domain,
        "records": records,
        "date": date
    })


def add_metadata(data):
    global_results["metadata"].append(data)


def get_results():
    return global_results
