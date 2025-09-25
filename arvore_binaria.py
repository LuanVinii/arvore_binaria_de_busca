class No:
    def __init__(self, valor, conexao_esquerda=None, conexao_direita=None):
        # Cria um nó da árvore com valor e possíveis filhos
        self.valor = valor
        self.conexao_esquerda = conexao_esquerda
        self.conexao_direita = conexao_direita

    def imprimir(self, nivel=0, tipo="Raiz"):
        # Exibe a árvore de forma visual no terminal
        # Indica se o nó é Raiz, Nó intermediário ou Folha
        espaco = "    " * nivel
        if not self.conexao_esquerda and not self.conexao_direita:
            print(f"{espaco}{tipo} (Folha): {self.valor}")
        else:
            print(f"{espaco}{tipo} (Nó): {self.valor}")
            if self.conexao_esquerda:
                self.conexao_esquerda.imprimir(nivel + 1, "Filho Esquerdo")
            if self.conexao_direita:
                self.conexao_direita.imprimir(nivel + 1, "Filho Direito")


class ArvoreBinariaBusca:
    def __init__(self):
        # Inicializa uma árvore vazia
        self.raiz = None

    def inserir(self, valor_inserido):
        # Insere um valor na árvore
        # Se a árvore estiver vazia, cria a raiz
        # Caso contrário, chama a função recursiva para posicionar
        if self.raiz is None:
            self.raiz = No(valor_inserido)
        else:
            self.inserir_recursivo(self.raiz, valor_inserido)

    def inserir_recursivo(self, no_atual, valor_inserido):
        # Função recursiva que percorre a árvore para inserir corretamente
        # Valores menores vão para a esquerda, maiores para a direita
        if no_atual is None:
            return No(valor_inserido)
        elif valor_inserido < no_atual.valor:
            no_atual.conexao_esquerda = self.inserir_recursivo(no_atual.conexao_esquerda, valor_inserido)
        elif valor_inserido > no_atual.valor:
            no_atual.conexao_direita = self.inserir_recursivo(no_atual.conexao_direita, valor_inserido)
        return no_atual

    def buscar(self, valor_inserido):
        # Procura um valor na árvore
        # Retorna o nó correspondente ou None se não encontrado
        if self.raiz is None:
            return None
        return self.buscar_recursivo(self.raiz, valor_inserido)

    def buscar_recursivo(self, no_atual, valor_inserido):
        # Percorre a árvore recursivamente para encontrar o valor
        # Vai para esquerda se o valor é menor, direita se for maior
        if no_atual is None:
            return None
        if valor_inserido == no_atual.valor:
            return no_atual
        if valor_inserido < no_atual.valor:
            return self.buscar_recursivo(no_atual.conexao_esquerda, valor_inserido)
        else:
            return self.buscar_recursivo(no_atual.conexao_direita, valor_inserido)

    def in_order(self):
        # Chama a função recursiva para imprimir todos os valores em ordem crescente
        self.in_order_recursivo(self.raiz)

    def in_order_recursivo(self, no_atual):
        # Percorre a árvore em ordem: esquerda, raiz, direita
        # Isso garante que os valores sejam exibidos do menor para o maior
        if no_atual is None:
            return
        self.in_order_recursivo(no_atual.conexao_esquerda)
        print(no_atual.valor, end=' ')
        self.in_order_recursivo(no_atual.conexao_direita)

if __name__ == "__main__":
    arvore = ArvoreBinariaBusca()

    while True:
        print("\nMenu:")
        print("1 - Inserir valor")
        print("2 - Buscar valor")
        print("3 - Imprimir árvore")
        print("4 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            valor_inserir = int(input("Valor a inserir: "))
            arvore.inserir(valor_inserir)
        elif opcao == "2":
            valor_buscar = int(input("Valor a buscar: "))
            no_encontrado = arvore.buscar(valor_buscar)
            if no_encontrado:
                print("Valor encontrado!")
            else:
                print("Valor não encontrado.")
        elif opcao == "3":
            if arvore.raiz:
                arvore.raiz.imprimir()
            else:
                print("Árvore vazia.")
        elif opcao == "4":
            break
        else:
            print("Opção inválida.")
