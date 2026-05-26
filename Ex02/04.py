#Um sistema de biblioteca utiliza um dicionário onde a chave é o ISBN do livro e o valor é uma lista [Titulo, Autor, Quantidade_Estoque]. Crie funções para emprestar_livro(isbn) (reduz estoque ou avisa se não há) e devolver_livro(isbn), que aumenta o estoque do livro devolvido.

#ordem = Titulo, Autor, quantidade
def emprestar_livro(N):
    if N <= 0:
        print("Não há livro para emprestar!")
    else:
        livros[f"{N}"][2] -= 1

def devolver_livro(N):
    livros[f"{N}"][2] += 1


livros = {"1":["Chapeuzinho vermelho", "Eu", 10 ],
          "2":["Os 3 porquinhos", "Eu Tbm", 5],
          "3":["Metamorfosse", "Um cara aí", 20]
          }

emprestar_livro(2)
devolver_livro(1)
print(livros)
