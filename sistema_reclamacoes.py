import tkinter as tk
import sqlite3
from tkinter import messagebox

conexao = sqlite3.connect("reclamacoes.db")
cursor = conexao.cursor()

cursor.execute(""" CREATE TABLE IF NOT EXISTS reclamacoes (
 id INTEGER PRIMARY KEY AUTOINCREMENT,
 nome TEXT NOT NULL,
 idade INTEGER NOT NULL,
 produto TEXT NOT NULL,
 texto TEXT NOT NULL
) """)

def registrar_reclamacao():
  #pega os valores passados nos campos da interface gráfica e manipula as strings (retira os espaços e o texto de reclamação começa com letra maiúscula)
  nome = campoNome.get().strip()
  idade = campoIdade.get().strip()
  produto = campoProduto.get().strip()
  # o texto de reclamação começa na linha 1 caractere 0 e acaba no final do texto(end)
  texto = campoReclamacao.get("1.0", "end").strip().capitalize()

  palavras_ofensivas = ["ruim", "péssimo", "lixo"]

  #a variavel palavra vai percorrer a lista palavras_ofensivas e trocar as palavras da lista por ***
  for palavra in palavras_ofensivas:
    texto = texto.replace(palavra, "***")

  #registra no arquivo e usa utf-8 para mostrar acentos
  with open("reclamacoes.txt", "a", encoding="utf-8") as arquivo:
    arquivo.write(f"Cliente: {nome}\n")
    arquivo.write(f"Idade: {idade}\n")
    arquivo.write(f"Produto: {produto}\n")
    arquivo.write(f"Reclamação: {texto}\n")
    arquivo.write("-" * 40 + "\n")

  # abri o arquivo reclamacoes.txt para leitura no modo binario
  with open("reclamacoes.txt", "rb") as arqOriginal:
    conteudo = arqOriginal.read()

  #abri o arquivo para escrita no modo binario
  with open("backup_reclamacoes.bin", "wb") as backupBin:
    backupBin.write(conteudo)

  cursor.execute(
    "INSERT INTO reclamacoes (nome, idade, produto, texto) VALUES (?, ?, ?, ?)",
    (nome, idade, produto, texto)
  )

  conexao.commit()

  messagebox.showinfo("Sucesso", "Reclamação registrada com sucesso!") # mostra a caixa de mensagem





def exibir_reclamacoes():
  with open ("reclamacoes.txt", "r") as arquivo:
    conteudo = arquivo.read()
    print(conteudo)
  
  janela_exibir = tk.Toplevel()
  janela_exibir.title("Reclamações")

  texto = tk.Text(janela_exibir)
  texto.pack()

  texto.insert("1.0", conteudo)# insere na linha 1 e caractere 0
  texto.config(state = "disabled") # desabilita o edição do texto, o usuário pode apenas ler





def exportar_relatorio():
  cursor.execute("SELECT nome, idade, produto, texto FROM reclamacoes")
  reclamacoes = cursor.fetchall()

  contagem_produtos = {}
  contagem_palavras = {"atraso": 0, "defeito": 0, "avaria": 0}

  with open("relatorio_final.txt", "w", encoding="utf-8") as arquivo:
    arquivo.write("RELATÓRIO FINAL DE RECLAMAÇÕES\n")
    arquivo.write("=" * 40 + "\n\n")
    
    for rec in reclamacoes:
      nome, idade, produto, texto = rec #declarando variáveis(campos da tabela reclamacoes) e atribuindo o valor de rec

      print(f"Processando reclamação de: {nome}")

      arquivo.write(f"Nome: {nome}\n")
      arquivo.write(f"Idade: {idade}\n")
      arquivo.write(f"Produto: {produto}\n")
      arquivo.write(f"Reclamação: {texto}\n")
      arquivo.write("-" * 40 + "\n")

      #se o produto ja existir no dicionário aumenta o contador em +1
      if produto in contagem_produtos:
        contagem_produtos[produto] += 1
      #se não existir cria a chave no dicionário com o valor 1, pois é a primeira vez que o produto apareceu
      else:
        contagem_produtos[produto] = 1

      # para cada palavra dentro do dicionário (atraso, defeito, avaria) conta quantas vezes a palavra aparece dentro da variavel texto e então soma essa quantidade ao valor atual no dicionário
      for palavra in contagem_palavras:
        contagem_palavras[palavra] += texto.count(palavra)

    arquivo.write("\n=== Resumo dos Produtos Mais Reclamados ===\n")
    #o for percorre todas as chaves e valores dentro do dicionário contagem_produtos e escreve no arquivo o produto e quantidade de vezes que esse produto apareceu nas reclamações
    #o metodo items() retorna os pares de chaves e o valor do dicionário (exemplo = produto: celular, quantidade: 3)
    for produto, quantidade in contagem_produtos.items():
      arquivo.write(f"{produto}: {quantidade}\n")
    
    arquivo.write("\n=== Contagem de Palavras-Chave ===\n")
    #escreve a palavra e a quantidade de vezes que essa palavra apareceu
    for palavra, quantidade in contagem_palavras.items():
      arquivo.write(f"{palavra}: {quantidade}\n")


janela = tk.Tk()

#criação do campo nome (label e campo de entrada)
labelNome = tk.Label(janela, text = "Nome:")
labelNome.pack()
campoNome = tk.Entry(janela)
campoNome.pack()

#criação do campo idade (label e campo de entrada)
labelIdade = tk.Label(janela, text = "Idade:")
labelIdade.pack()
campoIdade = tk.Entry(janela)
campoIdade.pack()

#criação do campo produto (label e campo de entrada)
labelProduto = tk.Label(janela, text = "Produto:")
labelProduto.pack()
campoProduto = tk.Entry(janela)
campoProduto.pack()

#criação do campo reclamação (label e campo de entrada)
labelReclamacao = tk.Label(janela, text = "Reclamação")
labelReclamacao.pack()
campoReclamacao = tk.Text(janela)
campoReclamacao.pack()

#criação do botão registrar
botaoRegistrar = tk.Button(janela, text = "Registrar Reclamação", command = registrar_reclamacao)
botaoRegistrar.pack()

#criação do botão exibir
botaoExibir = tk.Button(janela, text = "Exibir todas as reclamações", command = exibir_reclamacoes)
botaoExibir.pack()

#criação do botão exportar
botaoExportar = tk.Button(janela, text = "Exportar Relatório", command = exportar_relatorio)
botaoExportar.pack()

janela.mainloop()