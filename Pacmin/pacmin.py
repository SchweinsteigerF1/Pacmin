#!/usr/bin/env python3
from concurrent.futures import ThreadPoolExecutor
from rich.console import Console
import argparse
import os
import sys
import subprocess

C = Console()


class PacminError(Exception):
    pass


CONSULTAS_COM_RESULTADO_OPCIONAL = {
    ("pacman", "-Qu"),
    ("pacman", "-Qdt"),
    ("pacman", "-Qem"),
    ("pacman", "-Quq"),
    ("pacman", "-Qdtq"),
    ("pacman", "-Qemq"),
}

MENSAGENS_SEM_RESULTADO = (
    "no applicable packages found",
    "no packages found",
)


def obter_pacotes(cmd: list[str]) -> list[str]:
    try:
        ambiente = os.environ.copy()
        ambiente["LC_ALL"] = "C"
        resultado = subprocess.run(cmd, capture_output=True, text=True, env=ambiente)
    except FileNotFoundError as exc:
        raise PacminError("o comando 'pacman' não foi encontrado.") from exc
    except OSError as exc:
        raise PacminError(f"não foi possível executar 'pacman': {exc}") from exc

    if resultado.returncode != 0:
        erro = resultado.stderr.strip()
        if (
            resultado.returncode == 1
            and not resultado.stdout.strip()
            and (
                any(erro.lower().endswith(mensagem) for mensagem in MENSAGENS_SEM_RESULTADO)
                or (
                    tuple(cmd) in CONSULTAS_COM_RESULTADO_OPCIONAL
                    and not erro
                )
            )
        ):
            return []

        detalhe = f": {erro}" if erro else "."
        comando = " ".join(cmd)
        raise PacminError(
            f"'{comando}' terminou com código {resultado.returncode}{detalhe}"
        )

    return resultado.stdout.splitlines()


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Pacmin - Pacman Inspector",
        epilog="Sem opções, exibe um resumo das categorias de pacotes.",
    )
    consultas = parser.add_argument_group("consultas")
    consultas.add_argument("-i", "--instalados", action="store_true", help="Lista todos os pacotes instalados")
    consultas.add_argument("-u", "--atualizaveis", action="store_true", help="Lista os pacotes atualizáveis")
    consultas.add_argument("-o", "--orfaos", action="store_true", help="Lista os pacotes órfãos")
    consultas.add_argument("-e", "--externos", action="store_true", help="Lista os pacotes externos, incluindo AUR e locais")
    args = parser.parse_args()

    try:
        C.print("[bold green]   Pacmin - Pacman Inspector[/bold green]")
        C.print("[bold black]Copyright Schweinsteiger Pacheco Dias. All rights reserved.[/bold black]\n")

        consulta_selecionada = (
            args.instalados
            or args.atualizaveis
            or args.orfaos
            or args.externos
        )

        if args.instalados:
            for pkg in obter_pacotes(["pacman", "-Q"]):
                C.print(f"[green]•[/green] {pkg}")

        if args.atualizaveis:
            pacotes = obter_pacotes(["pacman", "-Qu"])
            if not pacotes:
                C.print("[yellow]Nenhum pacote para atualizar.[/yellow]")
            for pkg in pacotes:
                C.print(f"[yellow]•[/yellow] {pkg}")

        if args.orfaos:
            pacotes = obter_pacotes(["pacman", "-Qdt"])
            if not pacotes:
                C.print("[green]Nenhum pacote órfão encontrado.[/green]")
            for pkg in pacotes:
                C.print(f"[red]•[/red] {pkg}")

        if args.externos:
            pacotes = obter_pacotes(["pacman", "-Qem"])
            if not pacotes:
                C.print("[dim]Nenhum pacote externo encontrado.[/dim]")
            for pkg in pacotes:
                C.print(f"[bright_black]•[/bright_black] {pkg}")

        if consulta_selecionada:
            return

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
    except PacminError as exc:
        parser.exit(1, f"{parser.prog}: erro: {exc}\n")
    except KeyboardInterrupt:
        C.print("[bold red]Abortado pelo usuario![/bold red]")
        sys.exit(0)
        


if __name__ == "__main__":
    main()
