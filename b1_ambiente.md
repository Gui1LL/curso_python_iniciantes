# Parte B1 — Ambiente de desenvolvimento (básico, 1 a 10)

## 1. Atualizar a lista de pacotes do Ubuntu
```
sudo apt update
```
Atualiza a **lista** de programas disponíveis e suas versões, consultando os repositórios. Não instala nem atualiza nada, só deixa o sistema sabendo o que existe de novo. Para atualizar os programas de fato, usa-se depois `sudo apt upgrade`.

## 2. Ver a versão do Python
```
python --version
```
No Ubuntu, geralmente é `python3 --version`.

## 3. Ver a versão do pip
```
pip --version
```
No Ubuntu, geralmente é `pip3 --version`. O pip é o instalador de bibliotecas do Python.

## 4. Site oficial do instalador do Python para Windows
https://www.python.org/downloads/

## 5. Por que marcar "Add Python to PATH" no Windows
O PATH é a lista de pastas onde o Windows procura programas quando digitamos um comando. Marcando essa opção, o comando `python` funciona no terminal a partir de qualquer pasta. Sem ela, aparece o erro "python não é reconhecido como comando".

## 6. Extensões do VS Code para Python
- **Python (Microsoft):** permite rodar e depurar código Python, selecionar o interpretador e o ambiente virtual.
- **Pylance:** autocompletar, verificação de erros enquanto digita e a explicação das funções ao passar o mouse.

## 7. Pasta meus_projetos com script de saudação
```
mkdir meus_projetos
cd meus_projetos
code ola.py
```
Conteúdo do `ola.py`:
```python
print("Olá! Meu primeiro script em Python.")
```
Executar pelo terminal:
```
python ola.py
```

## 8. O que é um ambiente virtual
É uma pasta isolada com o seu próprio Python e as suas próprias bibliotecas, separada para cada projeto. Resolve o problema de conflito de versões: um projeto pode usar uma versão de uma biblioteca e outro projeto outra versão, sem um atrapalhar o outro.

## 9. Criar um ambiente virtual chamado venv
```
python -m venv venv
```
O primeiro `venv` é o módulo do Python que cria ambientes. O segundo é o nome da pasta que será criada.

## 10. Desativar o ambiente virtual
```
deactivate
```
