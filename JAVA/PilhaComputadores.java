import java.util.Stack;

/**
 * Pilha de computadores como TAD
 * Contexto: computadores empilhados para manutenção (último colocado sai primeiro)
 * Operações:
 * - push: adicionar computador
 * - pop: remover computador do topo
 * - peek: consultar computador do topo
 * - isEmpty: verificar se a pilha está vazia
 */
public class PilhaComputadores {

    public static void main(String[] args) {

        Stack<String> pilha = new Stack<>();

        // Inserindo computadores
        pilha.push("PC-01");
        pilha.push("PC-02");
        pilha.push("PC-03");

        // Consultar topo
        System.out.println("Topo da pilha: " + pilha.peek());

        // Remover computador do topo
        System.out.println("Computador removido: " + pilha.pop());

        // Verificação se está vazia
        System.out.println(pilha.isEmpty() ? "Pilha vazia!" : "Ainda há computadores na pilha");

        // Estado atual da pilha
        System.out.println("Estado atual da pilha: " + pilha);
    }
}