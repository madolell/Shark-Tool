import requests

def check(email):

    url = f"https://api.xposedornot.com/v1/breach-analytics?email={email}"

    results = []

    try:

        r = requests.get(url, timeout=10)

        if r.status_code != 200:
            return results

        data = r.json()

        breaches = data.get("ExposedBreaches", {}).get("breaches_details", [])

        for breach in breaches:

            results.append({

                "source": "XposedOrNot",
                "breach": breach.get("breach","Unknown"),
                "domain": breach.get("domain","Unknown"),
                "industry": breach.get("industry","Unknown"),
                "details": breach.get("details","Unknown"),
                "password_risk": breach.get("password_risk","Unknown"),
                "verified": breach.get("verified","Unknown"),
                "searchable": breach.get("searchable","Unknown"),
                "xposed_data": breach.get("xposed_data","Unknown"),
                "date": breach.get("xposed_date","Unknown"),
                "records": breach.get("xposed_records","Unknown")

            })

    except Exception as e:

        print("XposedOrNot error:", e)

    return results
