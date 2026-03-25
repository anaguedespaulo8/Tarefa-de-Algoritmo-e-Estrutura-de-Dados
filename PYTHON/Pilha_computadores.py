class PilhaComputadores:
    
    #Pilha de Computadores como TAD
    #Contexto: computadores empilhados para manutenção (último colocado sai primeiro)
    
    #Operações:
    #pop: remover computador do topo
    #peek: consultar computador do topo
    #is_empty: verificar se a pilha está vazia
    
    def __init__(self):
        #Inicializa uma pilha vazia
        self.itens = []

    def push(self, computador):
        #Adiciona um computador ao topo da pilha
        self.itens.append(computador)

    def pop(self):
        #Remove e retorna o computador do topo
        if not self.is_empty():
            return self.itens.pop()
        else:
            print("Pilha vazia! Nenhum computador para remover.")
            return None

    def peek(self):
        #Consulta o computador do topo sem remover
        if not self.is_empty():
            return self.itens[-1]
        else:
            print("Pilha vazia! Nenhum computador no topo.")
            return None

    def is_empty(self):
        #Verifica se a pilha está vazia
        return len(self.itens) == 0

if __name__ == "__main__":
    pilha = PilhaComputadores()
    pilha.push("PC-01")
    pilha.push("PC-02")
    pilha.push("PC-03")

    print("Topo da pilha:", pilha.peek())
    print("Removido:", pilha.pop())
    print("Pilha vazia?", pilha.is_empty())
    print("Estado atual:", pilha.itens)