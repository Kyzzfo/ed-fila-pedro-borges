class Process:
    def __init__(self, data, remain_time):
        self.data = data
        self.remain_time = remain_time
        self.next = None

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def is_empty(self):
        return self.front is None

    # Ajustado: agora recebe o objeto 'process_node' pronto
    def enqueue(self, process_node):
        process_node.next = None # Garante que o próximo seja nulo ao reentrar
        if self.rear is None:
            self.front = self.rear = process_node
            return
        self.rear.next = process_node
        self.rear = process_node

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Fila vazia")
        temp = self.front
        self.front = temp.next
        if self.front is None:
            self.rear = None
        return temp # Retorna o objeto completo, não apenas o dado


q = Queue()
q.enqueue(Process("P1", 10))
q.enqueue(Process("P2", 4))
q.enqueue(Process("P3", 7))

QUANTUM = 3

print(f"Iniciando Escalonamento Round-Robin (Quantum: {QUANTUM})\n")

while not q.is_empty():
    # 1. Remove o processo do início
    p_atual = q.dequeue()
    
    # 2. Mostra execução (usando .data pois é onde está o nome "P1", "P2"...)
    print(f"Executando {p_atual.data} (Tempo Restante: {p_atual.remain_time}s)")
    
    tempo_processado = min(p_atual.remain_time, QUANTUM)
    p_atual.remain_time -= tempo_processado
    
    # 3. Lógica de reentrada ou finalização
    if p_atual.remain_time > 0:
        print(f"  -> {p_atual.data} não terminou. Voltando para a fila.")
        q.enqueue(p_atual) 
    else:
        print(f"  -> {p_atual.data} CONCLUÍDO.")

print("\nTodos os processos foram finalizados.")