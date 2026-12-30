# Conferir e instalar o que falta

Leia só quando algo faltar. **Nada se instala sem o "sim" da pessoa**, e a instalação não está nas permissões automáticas da skill: o Claude Code também pede confirmação.

| Programa | Para quê | Obrigatório? | Como conferir |
|---|---|---|---|
| **Python 3.9 ou mais novo** | Todas as contas e a página | Sim. Sem ele, explique e pare | `python3 --version`. No Windows, tente também `python --version` e `py --version`, e use nos comandos o que responder |
| **pdftotext** (pacote Poppler) | Ler o PDF da declaração de IR | Só se a pessoa quiser usar o PDF | `pdftotext -v` |

Não há mais nada: os scripts só usam o que já vem no Python. Não crie ambiente virtual nem instale pacote com `pip`.

## A janela

Diga **o que falta, para que serve e o comando exato**:

> "Falta o Python, que faz as contas da análise. É gratuito. Posso instalar com `brew install python`?"
> Pode instalar · Eu mesmo instalo · Agora não

- **Pode instalar:** rode, confira com o comando da tabela e continue de onde parou. Se falhar, mostre o erro em uma frase e o comando. Não tente outro caminho sem perguntar de novo.
- **Eu mesmo instalo:** mostre o comando, espere e confira.
- **Agora não:** sem Python, pare e diga como voltar. Sem pdftotext, siga a análise sem o PDF.

## O comando

| Sistema | Python | pdftotext |
|---|---|---|
| Mac com Homebrew (`brew --version` responde) | `brew install python` | `brew install poppler` |
| Mac sem Homebrew | `xcode-select --install`. Abre uma janela do próprio Mac, que a pessoa confirma | Precisa do Homebrew: mostre https://brew.sh para ela instalar, ou siga sem o PDF |
| Windows | `winget install 9NQ7512CXL7T -e`, o instalador oficial do Python. Depois `py install` | `winget install -e --id oschwartz10612.Poppler`. Abra o terminal de novo depois |
| Ubuntu, Debian | `sudo apt install python3` | `sudo apt install poppler-utils` |
| Fedora | `sudo dnf install python3` | `sudo dnf install poppler-utils` |
| Arch | `sudo pacman -S python` | `sudo pacman -S poppler` |

**Mac novo:** o próprio `python3 --version` pode abrir a janela da Apple e responder "No developer tools were found". Explique que é a instalação do Python do Mac, peça para a pessoa confirmar a janela e confira de novo quando terminar.

**Comando com `sudo` pede a senha do computador**, e você não pode digitá-la nem pedi-la. Entregue o comando para a pessoa rodar aqui mesmo, com `!` na frente: `! sudo apt install python3`.

Só o Mac foi testado de verdade. No Windows e no Linux, avise que o comando vem da documentação de cada projeto.
