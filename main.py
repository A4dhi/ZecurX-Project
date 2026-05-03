import typer
from rich.console import Console
from rich.table import Table
import enumerator 
import ai_analyzer  # This imports your new AI Brain!

app = typer.Typer(help="ZecurX Cross-Platform AI Enumeration Tool")
console = Console()

@app.command()
def scan(
    os_info: bool = typer.Option(False, "--os", help="Scan Operating System info"),
    network: bool = typer.Option(False, "--network", help="Scan Network configurations"),
    processes: bool = typer.Option(False, "--processes", help="Scan running processes"),
    full: bool = typer.Option(False, "--full", help="Run a complete system enumeration")
):
    """
    Run system enumeration to gather data across Windows, Linux, or macOS.
    """
    console.print("[bold cyan]Starting ZecurX System Enumeration...[/bold cyan]\n")
    
    if full or os_info:
        console.print("[yellow][*] Gathering OS Information...[/yellow]")
        data = enumerator.get_os_info()
        table = Table(title="Operating System Information")
        table.add_column("Property", style="cyan", no_wrap=True)
        table.add_column("Value", style="magenta")
        for key, value in data.items():
            table.add_row(key, value)
        console.print(table)
        console.print() 

    if full or network:
        console.print("[yellow][*] Gathering Network Configurations...[/yellow]")
        net_data = enumerator.get_network_info()
        net_table = Table(title="Network Information")
        net_table.add_column("Property", style="cyan", no_wrap=True)
        net_table.add_column("Value", style="magenta")
        for key, value in net_data.items():
            net_table.add_row(key, value)
        console.print(net_table)
        console.print()

    if full or processes:
        console.print("[yellow][*] Gathering Top Processes...[/yellow]")
        proc_data = enumerator.get_running_processes()
        proc_table = Table(title="Top 5 Memory-Consuming Processes")
        proc_table.add_column("Process", style="cyan", no_wrap=True)
        proc_table.add_column("Details", style="magenta")
        for key, value in proc_data.items():
            proc_table.add_row(key, value)
        console.print(proc_table)
        console.print()

    console.print("[bold green][+] Scan complete![/bold green]")

@app.command()
def analyze():
    """
    Run AI/ML analysis on the collected system data.
    """
    console.print("[bold magenta]Starting AI Vulnerability Analysis...[/bold magenta]")
    console.print("[yellow][*] Gathering live system data and sending to Gemini AI...[/yellow]")
    console.print("[yellow][*] Waiting for AI Analyst response... (This might take a few seconds)[/yellow]\n")
    
    # Run the AI script
    report = ai_analyzer.run_vulnerability_scan()
    
    # Print the final report
    console.print("[bold cyan]=== ZecurX AI Security Report ===[/bold cyan]")
    console.print(report)
    console.print("\n[bold green][+] AI Analysis complete![/bold green]")

if __name__ == "__main__":
    app()