"""Module implementing a doubly linked circular list."""

from typing import Any, Iterator, Optional

class LinkedListItem:
    """Node in a doubly linked circular list."""

    def __init__(self, data: Any) -> None:
        """
        Initialize a list item.

        :param data: Data stored in the node (typically a Composition).
        """
        self._data = data
        self._next: Optional['LinkedListItem'] = None
        self._previous: Optional['LinkedListItem'] = None

    @property
    def data(self) -> Any:
        """Get data."""
        return self._data

    @property
    def next_item(self) -> 'LinkedListItem':
        """Get next item."""
        if self._next is None:
            raise ValueError("Next item is not set.")
        return self._next

    @next_item.setter
    def next_item(self, value: 'LinkedListItem') -> None:
        """Set next item."""
        self._next = value

    @property
    def previous_item(self) -> 'LinkedListItem':
        """Get previous item."""
        if self._previous is None:
            raise ValueError("Previous item is not set.")
        return self._previous

    @previous_item.setter
    def previous_item(self, value: 'LinkedListItem') -> None:
        """Set previous item."""
        self._previous = value

    def __repr__(self) -> str:
        """String representation."""
        return f"LinkedListItem(data={self.data})"


class LinkedList:
    """Base class for doubly linked circular list."""

    def __init__(self) -> None:
        """Initialize empty list."""
        self._first_item: Optional[LinkedListItem] = None
        self._size = 0

    @property
    def first_item(self) -> Optional[LinkedListItem]:
        """Get first item."""
        return self._first_item

    def append_left(self, item: Any) -> None:
        """Add item to the beginning of the list."""
        new_item = LinkedListItem(item)
        if self._first_item is None:
            self._first_item = new_item
            new_item.next_item = new_item
            new_item.previous_item = new_item
        else:
            last = self._first_item.previous_item
            new_item.next_item = self._first_item
            new_item.previous_item = last
            self._first_item.previous_item = new_item
            last.next_item = new_item
            self._first_item = new_item
        self._size += 1

    def append_right(self, item: Any) -> None:
        """Add item to the end of the list."""
        new_item = LinkedListItem(item)
        if self._first_item is None:
            self._first_item = new_item
            new_item.next_item = new_item
            new_item.previous_item = new_item
        else:
            last = self._first_item.previous_item
            new_item.next_item = self._first_item
            new_item.previous_item = last
            last.next_item = new_item
            self._first_item.previous_item = new_item
        self._size += 1

    append = append_right

    def remove(self, item: Any) -> None:
        """Remove item from list. Raises ValueError if not found."""
        if self._first_item is None:
            raise ValueError(f"{item} not in list")

        current = self._first_item
        start = current
        while True:
            if current.data == item:
                if self._size == 1:
                    self._first_item = None
                else:
                    prev_item = current.previous_item
                    next_item = current.next_item
                    prev_item.next_item = next_item
                    next_item.previous_item = prev_item
                    if current == self._first_item:
                        self._first_item = next_item
                self._size -= 1
                return
            current = current.next_item
            if current == start:
                break
        raise ValueError(f"{item} not in list")

    def insert(self, previous: Any, item: Any) -> None:
        """Insert item after previous item."""
        if self._first_item is None:
            raise ValueError("List is empty")
        current = self._first_item
        start = current
        while True:
            if current.data == previous:
                new_item = LinkedListItem(item)
                next_item = current.next_item
                new_item.next_item = next_item
                new_item.previous_item = current
                current.next_item = new_item
                next_item.previous_item = new_item
                self._size += 1
                return
            current = current.next_item
            if current == start:
                break
        raise ValueError(f"{previous} not in list")

    def last(self) -> Any:
        """Get last item's data."""
        if self._first_item is None:
            raise ValueError("List is empty")
        return self._first_item.previous_item.data

    def __len__(self) -> int:
        """Return number of items."""
        return self._size

    def __iter__(self) -> Iterator[Any]:
        """Return iterator over items."""
        if self._first_item is not None:
            current = self._first_item
            start = current
            while True:
                yield current.data
                current = current.next_item
                if current == start:
                    break
                
    def __getitem__(self, index: int) -> Any:
        """Get item by index."""
        if self._first_item is None:
            raise IndexError("List is empty")
        if index < 0 or index >= self._size:
            raise IndexError("Index out of range")
        current = self._first_item
        for _ in range(index):
            current = current.next_item
        return current.data

    def __contains__(self, item: Any) -> bool:
        """Check if item is in list."""
        if self._first_item is None:
            return False
        current = self._first_item
        start = current
        while True:
            if current.data == item:
                return True
            current = current.next_item
            if current == start:
                break
        return False

    def __reversed__(self) -> Iterator[Any]:
        """Return reverse iterator."""
        if self._first_item is not None:
            current = self._first_item.previous_item
            start = current
            while True:
                yield current.data
                current = current.previous_item
                if current == start:
                    break
