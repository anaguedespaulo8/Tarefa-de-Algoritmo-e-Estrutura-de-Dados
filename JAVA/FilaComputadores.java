import java.util.LinkedList;
import java.util.Queue;

/**
 * Fila de computadores como TAD
 * Contexto: computadores aguardando manutenção (primeiro chega, primeiro atendido)
 * Operações:
 * - enqueue (add): adicionar computador no final
 * - dequeue (poll): remover computador do início
 * - front (peek): consultar computador do início
 * - isEmpty: verificar se a fila está vazia
 */
public class FilaComputadores {

    public static void main(String[] args) {

        Queue<String> fila = new LinkedList<>();

        // Inserindo computadores na fila
        fila.add("PC-01");
        fila.add("PC-02");
        fila.add("PC-03");

        // Consultar primeiro da fila
        System.out.println("Primeiro da fila: " + fila.peek());

        // Remover computador do início
        System.out.println("Computador removido: " + fila.poll());

        // Verificação se está vazia
        System.out.println(fila.isEmpty() ? "Fila vazia!" : "Ainda há computadores na fila");

        // Estado atual da fila
        System.out.println("Estado atual da fila: " + fila);
    }
}