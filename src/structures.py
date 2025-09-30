# src/structures.py
from __future__ import annotations

from collections import deque
from typing import (
    Any,
    Callable,
    Deque,
    Dict,
    Generic,
    Iterable,
    Iterator,
    List,
    MutableMapping,
    Optional,
    Tuple,
    TypeVar,
    Union,
)

T = TypeVar("T")
K = TypeVar("K")
V = TypeVar("V")


class Stack(Generic[T]):
    # Implementación de una pila (LIFO) - Last In, First Out
    # Operaciones: push, pop, peek, size, is_empty, clear, to_list

    __slots__ = ("_data",)

    def __init__(self, iterable: Optional[Iterable[T]] = None) -> None:
        self._data: List[T] = []
        if iterable is not None:
            for item in iterable:
                self.push(item)

    def push(self, item: T) -> None:
        # Insertar elemento al tope de la pila
        self._data.append(item)

    def pop(self) -> T:
        # Remover y retornar elemento del tope
        if not self._data:
            raise IndexError("Stack underflow: pila vacía")
        return self._data.pop()

    def peek(self) -> T:
        # Ver elemento del tope sin removerlo
        if not self._data:
            raise IndexError("Stack underflow: pila vacía")
        return self._data[-1]

    def size(self) -> int:
        return len(self._data)

    def is_empty(self) -> bool:
        return len(self._data) == 0

    def clear(self) -> None:
        self._data.clear()

    def to_list(self) -> List[T]:
        return list(self._data)

    def __len__(self) -> int:
        return len(self._data)

    def __iter__(self) -> Iterator[T]:
        # Itera desde base a tope; cambia si prefieres del tope hacia abajo
        return iter(self._data)

    def __repr__(self) -> str:
        return f"Stack({self._data!r})"


class Queue(Generic[T]):
    # Implementación de una cola (FIFO) - First In, First Out
    # Usa deque para eficiencia O(1) en ambos extremos

    __slots__ = ("_data",)

    def __init__(self, iterable: Optional[Iterable[T]] = None) -> None:
        self._data: Deque[T] = deque()
        if iterable is not None:
            for item in iterable:
                self.enqueue(item)

    def enqueue(self, item: T) -> None:
        # Encolar elemento al final
        self._data.append(item)

    def dequeue(self) -> T:
        # Desencolar elemento del frente
        if not self._data:
            raise IndexError("Queue underflow: cola vacía")
        return self._data.popleft()

    def front(self) -> T:
        # Ver elemento del frente sin removerlo
        if not self._data:
            raise IndexError("Queue underflow: cola vacía")
        return self._data[0]

    def back(self) -> T:
        # Ver elemento del final sin removerlo
        if not self._data:
            raise IndexError("Queue underflow: cola vacía")
        return self._data[-1]

    def size(self) -> int:
        return len(self._data)

    def is_empty(self) -> bool:
        return len(self._data) == 0

    def clear(self) -> None:
        self._data.clear()

    def to_list(self) -> List[T]:
        return list(self._data)

    def __len__(self) -> int:
        return len(self._data)

    def __iter__(self) -> Iterator[T]:
        return iter(self._data)

    def __repr__(self) -> str:
        return f"Queue({list(self._data)!r})"


class OrderedTable(Generic[K, V]):
    # Tabla/diccionario con orden de inserción preservado
    # Combina dict + lista para mantener orden. Operaciones básicas O(1)

    __slots__ = ("_data", "_order")

    def __init__(self, iterable: Optional[Iterable[Tuple[K, V]]] = None) -> None:
        self._data: Dict[K, V] = {}
        self._order: List[K] = []
        if iterable is not None:
            for k, v in iterable:
                self.set(k, v)

    def set(self, key: K, value: V, *, move_to_end: bool = False) -> None:
        # Establecer valor para clave, preservando orden de inserción
        exists = key in self._data
        self._data[key] = value
        if not exists:
            self._order.append(key)
        elif move_to_end:
            # Reposicionar clave al final
            idx = self._order.index(key)
            del self._order[idx]
            self._order.append(key)

    def get(self, key: K, default: Optional[V] = None) -> Optional[V]:
        # Obtener valor por clave, retorna default si no existe
        return self._data.get(key, default)

    def delete(self, key: K) -> None:
        # Eliminar clave y su valor, manteniendo orden
        if key not in self._data:
            raise KeyError(key)
        del self._data[key]
        idx = self._order.index(key)
        del self._order[idx]

    def contains(self, key: K) -> bool:
        return key in self._data

    def size(self) -> int:
        return len(self._data)

    def keys(self) -> Iterator[K]:
        for k in self._order:
            yield k

    def values(self) -> Iterator[V]:
        for k in self._order:
            yield self._data[k]

    def items(self) -> Iterator[Tuple[K, V]]:
        for k in self._order:
            yield (k, self._data[k])

    def clear(self) -> None:
        self._data.clear()
        self._order.clear()

    def pop(self, key: K) -> V:
        if key not in self._data:
            raise KeyError(key)
        value = self._data.pop(key)
        idx = self._order.index(key)
        del self._order[idx]
        return value

    def popitem(self, last: bool = True) -> Tuple[K, V]:
        if not self._order:
            raise KeyError("popitem(): tabla vacía")
        key = self._order[-1] if last else self._order[0]
        value = self._data.pop(key)
        if last:
            self._order.pop()
        else:
            del self._order[0]
        return (key, value)

    def move_to_end(self, key: K, last: bool = True) -> None:
        # Mover clave al final (o inicio) del orden
        if key not in self._data:
            raise KeyError(key)
        idx = self._order.index(key)
        del self._order[idx]
        if last:
            self._order.append(key)
        else:
            self._order.insert(0, key)

    def index_of(self, key: K) -> int:
        if key not in self._data:
            raise KeyError(key)
        return self._order.index(key)

    def get_by_index(self, index: int) -> Tuple[K, V]:
        try:
            key = self._order[index]
        except IndexError:
            raise IndexError(index)
        return (key, self._data[key])

    def update(
        self,
        other: Union[MutableMapping[K, V], Iterable[Tuple[K, V]]],
        *,
        move_to_end: bool = False,
    ) -> None:
        if hasattr(other, "items"):
            items = list(other.items())  # type: ignore
        else:
            items = list(other)  # type: ignore
        for k, v in items:
            self.set(k, v, move_to_end=move_to_end)

    def sort_by_key(self, reverse: bool = False) -> None:
        self._order.sort(reverse=reverse)

    def sort_by_value(self, key: Optional[Callable[[V], Any]] = None, reverse: bool = False) -> None:
        # Reordena según el valor asociado a cada clave
        self._order.sort(key=lambda k: (self._data[k] if key is None else key(self._data[k])), reverse=reverse)

    def to_dict(self) -> Dict[K, V]:
        # Retorna un dict en el orden actual
        return {k: self._data[k] for k in self._order}

    def __len__(self) -> int:
        return len(self._data)

    def __contains__(self, key: K) -> bool:
        return key in self._data

    def __iter__(self) -> Iterator[K]:
        return self.keys()

    def __repr__(self) -> str:
        items = ", ".join(f"{k!r}: {self._data[k]!r}" for k in self._order)
        return f"OrderedTable({{{items}}})"