import os
from datetime import datetime
from core.results import global_results
from core.results import clear_results

def run():

    if not any(global_results.values()):
        print("No data available. Run modules first.")
        input("\nPress Enter to return to menu")
        return

    # Crear carpeta reports si no existe
    if not os.path.exists("reports"):
        os.makedirs("reports")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"reports/report_{timestamp}.html"

    html = f"""
    <html>
    <head>
        <title>SharkTool Report</title>
        <style>
            body {{
                font-family: Arial;
                background-color: #0f172a;
                color: #e2e8f0;
                padding: 20px;
            }}
            h1 {{
                color: #38bdf8;
            }}
            h2 {{
                color: #22c55e;
            }}
            table {{
                width: 100%;
                border-collapse: collapse;
                margin-bottom: 20px;
            }}
            th, td {{
                border: 1px solid #334155;
                padding: 10px;
                text-align: left;
            }}
            th {{
                background-color: #1e293b;
            }}
            tr:nth-child(even) {{
                background-color: #020617;
            }}
        </style>
    </head>
    <body>

    <h1>SharkTool OSINT Report</h1>
    <p>Generated: {timestamp}</p>
    """

    # =========================
    # USERNAMES
    # =========================
    html += "<h2>Usernames</h2>"

    if global_results["usernames"]:
        html += "<table><tr><th>Site</th><th>Profile</th></tr>"

        for r in global_results["usernames"]:
            html += f"<tr><td>{r['site']}</td><td><a href='{r['url']}' target='_blank'>{r['url']}</a></td></tr>"

        html += "</table>"
    else:
        html += "<p>No username results</p>"

    # =========================
    # EMAIL ACCOUNTS
    # =========================
    html += "<h2>Email Accounts</h2>"

    if global_results["emails"]:
        html += "<table><tr><th>Service</th></tr>"

        for e in global_results["emails"]:
            html += f"<tr><td>{e['service']}</td></tr>"

        html += "</table>"
    else:
       html += "<p>No email accounts found</p>"

    # =========================
    # BREACHES
    # =========================
    html += "<h2>Breaches</h2>"

    if global_results["breaches"]:
        html += "<table><tr><th>Breach</th><th>Domain</th><th>Records</th><th>Date</th></tr>"

        for b in global_results["breaches"]:
            html += f"<tr><td>{b['breach']}</td><td>{b['domain']}</td><td>{b['records']}</td><td>{b['date']}</td></tr>"

        html += "</table>"
    else:
        html += "<p>No breaches found</p>"

    # =========================
    # METADATA
    # =========================
    html += "<h2>Metadata</h2>"

    if global_results["metadata"]:
        for m in global_results["metadata"]:
            html += "<table>"

            for key, value in m.items():
                html += f"<tr><th>{key}</th><td>{value}</td></tr>"

            html += "</table>"
    else:
        html += "<p>No metadata available</p>"

    # =========================
    # FINAL
    # =========================
    html += """
    </body>
    </html>
    """

    # Guardar archivo
    with open(filename, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"\nReport generated: {filename}")

    clear_results()

    input("\nPress Enter to return to menu")
