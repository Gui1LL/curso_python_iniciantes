# Python para Iniciantes — Lista de Exercícios

Material de estudo e prática de lógica de programação e Python, elaborado pelo **Prof. Mestrando Érico Borgonove**.

A lista reúne **850 atividades**: 50 questões de algoritmos em linguagem natural e 800 exercícios de Python organizados por assunto. Pode ser utilizada no estudo individual ou como apoio às aulas.

## Acesse o material

| Formato | Arquivo | Uso sugerido |
| --- | --- | --- |
| Markdown | [Ler a lista de exercícios](lista_de_exercicios.md) | Consultar diretamente no GitHub |
| PDF | [Abrir a versão em PDF](Python-Iniciantes-Lista.pdf) | Ler, baixar ou imprimir |
| Word | [Baixar a versão em Word](Python-Iniciantes-Lista.docx) | Trabalhar com o documento editável |

## Conteúdo

### Parte A — Algoritmos em linguagem natural

São **50 questões** para praticar a descrição de procedimentos com passos numerados, decisões e repetições, antes de escrever código.

### Parte B — Exercícios de Python

São **800 exercícios**, distribuídos em 23 grupos:

| Grupo | Assunto | Exercícios |
| --- | --- | --- |
| B1 | Ambiente de desenvolvimento | 1–25 |
| B2 | Variáveis e tipos de dados | 26–75 |
| B3 | Entrada e saída de dados | 76–125 |
| B4 | Operadores aritméticos | 126–165 |
| B5 | Operadores de comparação, lógicos, de atribuição, de identidade e de pertinência | 166–210 |
| B6 | Estruturas condicionais: `if`, `else` e `elif` | 211–275 |
| B7 | Condicionais aninhados, operador ternário, `in` e `match-case` | 276–320 |
| B8 | Estrutura de repetição `for` | 321–365 |
| B9 | Estrutura de repetição `while` | 366–405 |
| B10 | `break`, `continue`, `else` em laços e laços aninhados | 406–445 |
| B11 | Funções: definição, parâmetros e retorno | 446–490 |
| B12 | Parâmetros padrão, `*args`, `**kwargs`, escopo, docstring e type hints | 491–530 |
| B13 | Funções `lambda`, `map`, `filter` e `sorted` | 531–560 |
| B14 | Casos de teste e cenários de teste | 561–575 |
| B15 | Listas | 576–615 |
| B16 | Compreensão de listas | 616–635 |
| B17 | Dicionários | 636–665 |
| B18 | Tuplas e sets | 666–695 |
| B19 | Strings: fatiamento e métodos | 696–725 |
| B20 | Tratamento de erros: `try`, `except`, `else` e `finally` | 726–750 |
| B21 | Arquivos: leitura e escrita | 751–770 |
| B22 | Módulos e bibliotecas | 771–785 |
| B23 | Boas práticas e depuração | 786–800 |

## Como estudar

1. Comece pela Parte A e escreva os algoritmos em linguagem natural, seguindo as orientações dos enunciados.
2. Avance pelos grupos da Parte B na ordem apresentada.
3. Salve suas soluções em arquivos `.py`, identificando cada exercício pelo número, como `exercicio_026.py`.
4. Execute as soluções e teste diferentes entradas, incluindo situações de limite e erros quando fizer sentido.
5. Revise os resultados e procure tornar o código mais claro a cada tentativa.

Para executar as soluções, utilize **Python 3**. Os exercícios com `match-case` exigem **Python 3.10 ou superior**.

Exemplo de execução de uma solução criada por você:

```bash
python exercicio_026.py
```

## Ambiente virtual: Windows, Ubuntu e macOS

Um ambiente virtual mantém os pacotes de cada projeto separados. Nos exemplos, a pasta do ambiente se chama `.venv`. Abra o terminal na pasta onde você salvará suas soluções e execute os comandos correspondentes ao seu sistema.

Crie o ambiente apenas uma vez e ative-o sempre que abrir um novo terminal para estudar. Aqui, **atualizar** significa atualizar o `pip`, o gerenciador de pacotes, dentro do ambiente; isso não atualiza a versão do Python.

### Windows — PowerShell

Com o Python 3 instalado, execute os comandos na ordem:

```powershell
# 1. Criar o ambiente virtual
py -3 -m venv .venv

# 2. Ativar
.\.venv\Scripts\Activate.ps1

# 3. Atualizar o pip dentro do ambiente ativo
python -m pip install --upgrade pip

# 4. Desativar ao terminar
deactivate
```

Se o comando `py` não estiver disponível, utilize `python -m venv .venv`, após confirmar com `python --version` que ele executa o Python 3.

Se o PowerShell bloquear a ativação por causa da política de execução, permita scripts locais **somente na sessão atual** e tente ativar novamente:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
.\.venv\Scripts\Activate.ps1
```

No **Prompt de Comando (CMD)**, use os comandos abaixo no lugar dos comandos do PowerShell:

```bat
py -3 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
deactivate
```

### Ubuntu — Bash

Instale o Python e o suporte a ambientes virtuais, caso ainda não estejam disponíveis:

```bash
sudo apt update
sudo apt install python3 python3-venv
```

Depois, na pasta das suas soluções:

```bash
# 1. Criar o ambiente virtual
python3 -m venv .venv

# 2. Ativar
source .venv/bin/activate

# 3. Atualizar o pip dentro do ambiente ativo
python -m pip install --upgrade pip

# 4. Desativar ao terminar
deactivate
```

### macOS — Zsh ou Bash

Com o Python 3 instalado e disponível pelo comando `python3`, execute:

```bash
# 1. Criar o ambiente virtual
python3 -m venv .venv

# 2. Ativar
source .venv/bin/activate

# 3. Atualizar o pip dentro do ambiente ativo
python -m pip install --upgrade pip

# 4. Desativar ao terminar
deactivate
```

### Conferir o ambiente e atualizar pacotes

Após ativar, o terminal normalmente exibe `(.venv)`. Em qualquer um dos três sistemas, confira o caminho do Python utilizado:

```bash
python -c "import sys; print(sys.executable)"
```

O caminho deve apontar para a pasta `.venv` do projeto. Para atualizar um pacote instalado, substitua `nome_do_pacote` pelo nome real e execute com o ambiente ativo:

```bash
python -m pip install --upgrade nome_do_pacote
```

Desativar não apaga o ambiente: para voltar a usá-lo, execute novamente o comando de ativação do seu sistema. Mantenha a pasta `.venv/` fora dos commits, adicionando essa linha ao `.gitignore` do seu projeto de soluções.

Referências: [documentação do módulo venv](https://docs.python.org/pt-br/3/library/venv.html) e [tutorial de ambientes virtuais e pacotes](https://docs.python.org/pt-br/3/tutorial/venv.html).

## Autor

**Prof. Mestrando Érico Borgonove**

[Perfil no GitHub](https://github.com/EricoBorgonove)
