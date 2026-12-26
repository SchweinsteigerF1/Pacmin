<div align="center">
  <img src="assets/logotipo.png" alt="Pacmin" width="220">

# Pacmin

**Um inspetor rápido, leve e elegante para o gerenciador de pacotes do Arch Linux**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Arch Linux](https://img.shields.io/badge/Arch_Linux-Pacman-1793D1?logo=arch-linux&logoColor=white)](https://archlinux.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![AUR](https://img.shields.io/badge/AUR-em_breve-1793D1)](https://aur.archlinux.org/)

</div>

O **Pacmin** é uma ferramenta de linha de comando que consulta o Pacman e apresenta, de forma clara e objetiva, informações sobre pacotes instalados, atualizações disponíveis, dependências órfãs e pacotes externos.

ATENÇÃO! O Pacmin não foi feito pra subistituir o Pacman ele foi feito para deixar mais simples á verificação de pacotes. 

<div align="center">
  <img src="assets/schweinsteigerf1-pacmin-diagram.png" alt="Visão geral do Pacmin" width="720">
</div>

## Recursos

- Mostra o resumo geral dos pacotes em uma única execução
- Lista todos os pacotes instalados
- Identifica pacotes disponíveis para atualização
- Detecta dependências órfãs
- Lista pacotes externos, incluindo pacotes do AUR e locais
- Utiliza execução paralela para agilizar as consultas
- Apresenta resultados coloridos e formatados com [Rich](https://github.com/Textualize/rich)

## Pré-requisitos

- Arch Linux ou derivado compatível com `pacman`
- Python 3.10 ou superior
- Dependência Python: `rich`

## Instalação

### A partir do código-fonte

```bash
git clone https://github.com/SchweinsteigerF1/Pacmin.git
cd Pacmin

python -m venv .venv
source .venv/bin/activate
python -m pip install rich
```

### AUR

> **Em breve disponível no AUR.**<br>
> Assim que o pacote estiver publicado, a instalação poderá ser feita com seu AUR helper favorito.
> Por enquanto você consegue instalar localmente usando o comando abaixo

```bash
git clone https://github.com/SchweinsteigerF1/Pacmin
cd Pacmin
makepkg -si
```

## Uso

Execute o Pacmin sem opções para ver o resumo geral:

```bash
./Pacmin/pacmin.py
```

Como o arquivo possui um *hashbang* (`#!/usr/bin/env python3`) e permissão de execução, ele pode ser iniciado diretamente pelo terminal:
Caso ocorra um erro de permissão, aplique:

```bash
chmod +x ./Pacmin/pacmin.py
```

Exemplo de execução:

```bash
./Pacmin/pacmin.py --argumento
```

O resumo exibirá:

| Categoria | Descrição |
|---|---|
| Instalados | Todos os pacotes presentes no sistema |
| Atualizáveis | Pacotes que possuem atualização disponível |
| Órfãos | Pacotes instalados sem dependência necessária |
| Externos | Pacotes externos ao repositório oficial, incluindo AUR e locais |

### Opções

```text
-i, --instalados   Lista todos os pacotes instalados
-u, --atualizaveis Lista os pacotes atualizáveis
-o, --orfaos       Lista os pacotes órfãos
-e, --externos     Lista pacotes externos
-h, --help         Exibe a ajuda
```

### Exemplos

```bash
# Resumo geral
./Pacmin/pacmin.py

# Apenas pacotes atualizáveis
./Pacmin/pacmin.py --atualizaveis

# Pacotes instalados
./Pacmin/pacmin.py --instalados

# Pacotes órfãos
./Pacmin/pacmin.py --orfaos

# Pacotes externos
./Pacmin/pacmin.py --externos
```

## Estrutura do projeto

```text
Pacmin/
├── assets/
│   ├── logotipo.png
│   └── schweinsteigerf1-pacmin-diagram.png
├── Pacmin/
│   └── pacmin.py
├── LICENSE
└── README.md
```

## Licença

Distribuído sob a licença [MIT](LICENSE).

---

<div align="center">
  Desenvolvido por <strong>Schweinsteiger Pacheco Dias</strong>
</div>
