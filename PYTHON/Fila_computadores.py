from collections import deque

class FilaComputadores:
    
    #Fila de Computadores como TAD
    #Contexto: computadores aguardando manutenção (primeiro chega, primeiro atendido)
    
    #Operações:
    #enqueue: adicionar computador no final
    #dequeue: remover computador do início
    #front: consultar computador do início
    #is_empty: verificar se a fila está vazia

    def __init__(self):
        #Inicializa uma fila vazia
        self.itens = deque()

    def enqueue(self, computador):
        #Adiciona um computador ao final da fila
        self.itens.append(computador)

    def dequeue(self):
        #Remove e retorna o computador do início
        if not self.is_empty():
            return self.itens.popleft()
        else:
            print("Fila vazia! Nenhum computador para remover.")
            return None

    def front(self):
        #Consulta o computador do início sem remover
        if not self.is_empty():
            return self.itens[0]
        else:
            print("Fila vazia! Nenhum computador no início.")
            return None

    def is_empty(self):
        #Verifica se a fila está vazia
        return len(self.itens) == 0

if __name__ == "__main__":
    fila = FilaComputadores()
    fila.enqueue("PC-01")
    fila.enqueue("PC-02")
    fila.enqueue("PC-03")

    print("Primeiro da fila:", fila.front())
    print("Removido:", fila.dequeue())
    print("Fila vazia?", fila.is_empty())
    print("Estado atual:", list(fila.itens))