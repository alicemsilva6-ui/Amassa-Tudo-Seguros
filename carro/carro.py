import databasesqlite as banco
import database as bancos

def menu_principal():
    print("")
    print("""
    ========== Amassa Tudo Seguros ==========
    
    Escolha um Banco para Cadastro:
    1- Versão 1 (SQLite - Banco Local)
    2- Versão 2 (MySQL - Servidor)
    """)
    bnc = int(input("Digite sua escolha: "))

def menu():
    print("")
    print("""
    ========== Amassa Tudo Seguros ==========
    
    1- Cadastrar Cliente
    2- Listar Clientes
    3- Registrar Sinistro
    4- Listar Sinistros
    5- Atualizar Status do Sinistro
    6- Excluir Cliente
    7- Sair
    
    """)
