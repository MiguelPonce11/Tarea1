# examples/demo.py
from src.structures import Stack, Queue, OrderedTable


def demo_stack() -> None:
    # Demuestra las operaciones básicas de la pila (LIFO): push, peek, pop
    print("STACK")
    s = Stack[int]()  # Crear pila vacía
    for i in range(1, 6):
        s.push(i)  # Insertar elementos (LIFO)
    print("Contenido:", s.to_list())
    print("Peek:", s.peek())  # Ver el tope sin remover
    while not s.is_empty():
        print("Pop:", s.pop())  # Remover del tope
    print("Stack vacío:", s.to_list())


def demo_queue() -> None:
    # Demuestra las operaciones básicas de la cola (FIFO): enqueue, front, back, dequeue
    print("\nQUEUE")
    q = Queue[str]()  # Crear cola vacía
    for w in ["uno", "dos", "tres"]:
        q.enqueue(w)  # Encolar al final (FIFO)
    print("Contenido:", q.to_list())
    print("Front:", q.front(), "Back:", q.back())  # Ver frente y final
    while not q.is_empty():
        print("Dequeue:", q.dequeue())  # Desencolar del frente
    print("Queue vacía:", q.to_list())


def demo_table() -> None:
    # Demuestra las operaciones de la tabla ordenada: set, get, move_to_end, sort, pop
    print("\nORDERED TABLE")
    t = OrderedTable[str, int]([("a", 3), ("b", 1), ("c", 2)])  # Crear tabla con datos iniciales
    print("Items:", list(t.items()))
    t.set("d", 4)  # Agregar nuevo elemento
    t.set("b", 10)  # Actualizar valor existente sin mover
    print("Tras set + update:", list(t.items()))
    t.move_to_end("b")  # Mover clave al final
    print("Tras move_to_end('b'):", list(t.items()))
    print("Valor de 'c':", t.get("c"))  # Obtener valor por clave
    print("Index de 'a':", t.index_of("a"))  # Obtener índice de clave
    print("get_by_index(2):", t.get_by_index(2))  # Obtener elemento por índice
    t.sort_by_value()  # Ordenar por valores
    print("Ordenado por valor:", list(t.items()))
    popped = t.pop("a")  # Remover y retornar valor por clave
    print("Pop 'a':", popped, "; Items:", list(t.items()))
    k, v = t.popitem(last=True)  # Remover último elemento
    print("Popitem(last=True):", (k, v), "; Items:", list(t.items()))


if __name__ == "__main__":
    demo_stack()
    demo_queue()
    demo_table()