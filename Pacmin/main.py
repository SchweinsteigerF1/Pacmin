#!/usr/bin/env python3
from concurrent.futures import ThreadPoolExecutor
from rich.console import Console
import argparse
import subprocess

C = Console()

def obter_pacotes(cmd: list[str]) -> list[str]:
    return subprocess.run(cmd, capture_output=True, text=True).stdout.splitlines()

def main() -> None:
    parser = argparse.ArgumentParser(description="Pacmin - Pacman Inspector")
    parser.add_argument("-i", "--instalados", action="store_true", help="Lista todos os pacotes instalados")
    parser.add_argument("-u", "--atualizaveis", action="store_true", help="Lista os pacotes atualizáveis")
    parser.add_argument("-o", "--orfaos", action="store_true", help="Lista os pacotes órfãos")
    parser.add_argument("-e", "--externos", action="store_true", help="Lista os pacotes externos (AUR)")
    args = parser.parse_args()

    C.print("[bold green]   Pacmin - Pacman Inspector[/bold green]")
    C.print("[bold black]Copyright Schweinsteiger Pacheco Dias. All rights reserved.[/bold black]\n")

    # Se alguma flag foi passada, lista apenas o grupo escolhido
    if args.instalados:
        for pkg in obter_pacotes(["pacman", "-Q"]):
            C.print(f"[green]•[/green] {pkg}")
        return

    if args.atualizaveis:
        pacotes = obter_pacotes(["pacman", "-Qu"])
        if not pacotes:
            C.print("[yellow]Nenhum pacote para atualizar.[/yellow]")
        for pkg in pacotes:
            C.print(f"[yellow]•[/yellow] {pkg}")
        return

    if args.orfaos:
        pacotes = obter_pacotes(["pacman", "-Qdt"])
        if not pacotes:
            C.print("[green]Nenhum pacote órfão encontrado.[/green]")
        for pkg in pacotes:
            C.print(f"[red]•[/red] {pkg}")
        return

    if args.externos:
        pacotes = obter_pacotes(["pacman", "-Qem"])
        if not pacotes:
            C.print("[dim]Nenhum pacote externo encontrado.[/dim]")
        for pkg in pacotes:
            C.print(f"[bright_black]•[/bright_black] {pkg}")
        return

    # Comportamento padrão (sem flags): mostra o resumo
    comandos = [
        ["pacman", "-Qq"],
        ["pacman", "-Quq"],
        ["pacman", "-Qdtq"],
        ["pacman", "-Qemq"],
    ]

    with C.status("[bold green]Verificando pacotes...[/bold green]", spinner="dots"):
        with ThreadPoolExecutor() as executor:
            total, atualizaveis, orfaos, externos = executor.map(obter_pacotes, comandos)

    C.print(f"[bold green]   Instalados:[/bold green] {len(total)}")
    C.print(f"[bold yellow]   Atualizáveis:[/bold yellow] {len(atualizaveis)}")
    C.print(f"[bold red]   Órfãos:[/bold red] {len(orfaos)}")
    C.print(f"[bold black]   Externos:[/bold black] {len(externos)}")

if __name__ == "__main__":
    main()
