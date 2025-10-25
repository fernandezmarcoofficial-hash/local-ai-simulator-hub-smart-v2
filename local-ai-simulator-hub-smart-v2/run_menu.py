#!/usr/bin/env python3
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from datetime import datetime
import json
import os

# === Local Imports ===
from ai_simulator import run_local_ai_simulator
from api_clients.github_client import get_github_data
from api_clients.spacex_client import get_spacex_data
from api_clients.weather_client import get_weather_data
from api_clients.jsonplaceholder_client import get_jsonplaceholder_data
from api_clients.crypto_client import get_crypto_data
from api_clients.dictionary_client import get_dictionary_data
from api_clients.news_client import get_news_data
from workflows.ai_scripting import run_ai_workflow
from utils.exporter import export_to_json, export_to_csv, export_to_html
from playground_server import start_playground_server

console = Console()
DATA_DIR = "data/responses"
os.makedirs(DATA_DIR, exist_ok=True)

# === Utility Functions ===
def save_response(filename, data):
    os.makedirs(DATA_DIR, exist_ok=True)
    path = os.path.join(DATA_DIR, filename)
    with open(path, "a") as f:
        json.dump(data, f, indent=2)
        f.write("\n")
    console.print(f"✅ Saved response to [green]{path}[/green]\n")

def print_header():
    console.print(Panel.fit("🤖 [bold cyan]Local AI Simulator & API Training Hub (Smart+)[/bold cyan]", expand=False))

def show_menu():
    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("Mode", justify="center", width=6)
    table.add_column("Description", width=30)
    table.add_column("Command Example", width=40)

    modes = [
        ("1", "Offline AI simulator", "Enter any creative or logical question"),
        ("2", "GitHub API", "Get repo data (simulated)"),
        ("3", "SpaceX API", "Fetch mock mission data"),
        ("4", "Weather", "View mock daily temperature"),
        ("5", "JSONPlaceholder", "Simulated sample data"),
        ("6", "Crypto", "Get fake BTC/ETH prices"),
        ("7", "Dictionary", "Generate random word definitions"),
        ("8", "News", "Get mock global headlines"),
        ("9", "API Playground", "Run local REST endpoints (localhost:8000)"),
        ("10", "AI Scripting Workflow", "Chain modules logically"),
        ("11", "Export Reports", "Save logs to JSON/CSV/HTML"),
        ("12", "Exit", "")
    ]
    for mode in modes:
        table.add_row(*mode)

    console.print(table)

# === Main Loop ===
def main():
    all_logs = []
    while True:
        os.system("clear")
        print_header()
        show_menu()

        choice = console.input("[bold yellow]Select option [1-12]: [/bold yellow]").strip()
        console.print()

        if choice == "1":
            prompt = console.input("[cyan]Enter your prompt:[/cyan] ")
            result = run_local_ai_simulator(prompt)
            console.print(Panel(json.dumps(result, indent=2), title="📡 local_simulator Result"))
            save_response("ai_simulator.json", result)
            all_logs.append(result)

        elif choice == "2":
            result = get_github_data()
            console.print(Panel(json.dumps(result, indent=2), title="🐙 GitHub Result"))
            save_response("github.json", result)
            all_logs.append(result)

        elif choice == "3":
            result = get_spacex_data()
            console.print(Panel(json.dumps(result, indent=2), title="🚀 SpaceX Result"))
            save_response("spacex.json", result)
            all_logs.append(result)

        elif choice == "4":
            result = get_weather_data()
            console.print(Panel(json.dumps(result, indent=2), title="☀️ Weather Result"))
            save_response("weather.json", result)
            all_logs.append(result)

        elif choice == "5":
            result = get_jsonplaceholder_data()
            console.print(Panel(json.dumps(result, indent=2), title="📦 JSONPlaceholder Result"))
            save_response("jsonplaceholder.json", result)
            all_logs.append(result)

        elif choice == "6":
            result = get_crypto_data()
            console.print(Panel(json.dumps(result, indent=2), title="💰 Crypto Result"))
            save_response("crypto.json", result)
            all_logs.append(result)

        elif choice == "7":
            result = get_dictionary_data()
            console.print(Panel(json.dumps(result, indent=2), title="📚 Dictionary Result"))
            save_response("dictionary.json", result)
            all_logs.append(result)

        elif choice == "8":
            result = get_news_data()
            console.print(Panel(json.dumps(result, indent=2), title="📰 News Result"))
            save_response("news.json", result)
            all_logs.append(result)

        elif choice == "9":
            console.print(Panel("🌐 Starting local REST API playground on [green]http://localhost:8000[/green]...\nPress Ctrl+C to stop.", title="API Playground"))
            start_playground_server()

        elif choice == "10":
            console.print(Panel("🧠 Running AI Scripting Workflow (Example: Crypto → Dictionary → Summary)", title="AI Workflow"))
            result = run_ai_workflow()
            console.print(Panel(json.dumps(result, indent=2), title="🤖 Workflow Output"))
            save_response("workflow.json", result)
            all_logs.append(result)

        elif choice == "11":
            console.print("💾 Exporting all logs...")
            export_to_json(all_logs, "data/logs/export.json")
            export_to_csv(all_logs, "data/logs/export.csv")
            export_to_html(all_logs, "data/logs/export.html")
            console.print("[green]All exports completed successfully![/green]\n")

        elif choice == "12":
            console.print("[bold red]Exiting... Goodbye![/bold red]")
            break

        else:
            console.print("[red]Invalid option, please try again.[/red]")

        console.input("\nPress [Enter] to continue...")

if __name__ == "__main__":
    main()
