# Estructuras de Datos: Stack, Queue y Ordered Table (Python)

## Requisitos
- Python >= 3.9 (se probó con 3.11)
- No requiere dependencias externas.

## Estructura del repo
- `src/structures.py`: Implementaciones de las estructuras.
- `examples/demo.py`: Programa de demostración.
- `tests/test_structures.py`: Pruebas unitarias (unittest).

## Cómo ejecutar la demo
```bash
python -m examples.demo
```

## Cómo correr las pruebas
```bash
python -m unittest discover -s tests -v
```

## Estructuras Implementadas

### Stack (LIFO - Last In, First Out)
- **Operaciones principales**: `push()`, `pop()`, `peek()`, `size()`, `is_empty()`, `clear()`
- **Complejidad**: Todas las operaciones son O(1) amortizado
- **Implementación**: Usa `list` de Python con operaciones en el extremo derecho

### Queue (FIFO - First In, First Out)  
- **Operaciones principales**: `enqueue()`, `dequeue()`, `front()`, `back()`, `size()`, `is_empty()`, `clear()`
- **Complejidad**: O(1) amortizado para todas las operaciones
- **Implementación**: Usa `collections.deque` para eficiencia en ambos extremos

### OrderedTable (Diccionario con orden de inserción)
- **Operaciones principales**: `set()`, `get()`, `delete()`, `contains()`, `keys()`, `values()`, `items()`, `pop()`, `popitem()`, `clear()`
- **Operaciones avanzadas**: `move_to_end()`, `index_of()`, `get_by_index()`, `sort_by_key()`, `sort_by_value()`
- **Complejidades**:
  - `set/get/delete`: O(1) promedio (dict)
  - `move_to_end`, `index_of`, `get_by_index`: O(n) por búsqueda en la lista
  - `sort_by_*`: O(n log n)
- **Implementación**: Combina `dict` + lista de orden, manteniendo orden de inserción

## Notas de implementación
- **Stack**: usa `list` con operaciones amortizadas O(1) en el extremo derecho.
- **Queue**: usa `collections.deque` para O(1) en ambos extremos.
- **OrderedTable**: combina `dict` + lista de orden, manteniendo orden de inserción.
  - Operaciones de reposicionamiento/índice son O(n).

## Ejemplos de uso

### Stack
```python
from src.structures import Stack

s = Stack[int]()
s.push(1)
s.push(2)
print(s.peek())  # 2
print(s.pop())   # 2
print(s.pop())   # 1
```

### Queue  
```python
from src.structures import Queue

q = Queue[str]()
q.enqueue("primero")
q.enqueue("segundo")
print(q.dequeue())  # "primero"
print(q.dequeue())  # "segundo"
```

### OrderedTable
```python
from src.structures import OrderedTable

t = OrderedTable[str, int]([("a", 1), ("b", 2)])
t.set("c", 3)
print(list(t.items()))  # [("a", 1), ("b", 2), ("c", 3)]
t.move_to_end("a")
print(list(t.items()))  # [("b", 2), ("c", 3), ("a", 1)]
```

## Licencia
MIT