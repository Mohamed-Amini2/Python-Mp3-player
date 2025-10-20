"""Module implementing playlist logic inheriting from LinkedList."""

from typing import Optional
from linked_list import LinkedList, LinkedListItem
from composition import Composition


class PlayList(LinkedList):
    """Playlist class inheriting from LinkedList, with playback
    functionality.
    """

    def __init__(self) -> None:
        """Initialize playlist."""
        super().__init__()
        self._current_item: Optional[LinkedListItem] = None

    @property
    def current(self) -> Optional[Composition]:
        """Get current track."""
        if self._current_item is None:
            return None
        return self._current_item.data

    def play_all(self, item: Composition) -> None:
        """Start playing from specified item."""
        if self._first_item is None:
            raise ValueError("Playlist is empty")
        current = self._first_item
        start = current
        while True:
            if current.data == item:
                self._current_item = current
                return
            current = current.next_item
            if current == start:
                break
        raise ValueError(f"{item} not in playlist")

    def next_track(self) -> Composition:
        """Go to next track. Loops back to first after last."""
        if self._current_item is None:
            if self._first_item is None:
                raise ValueError("Playlist is empty")
            self._current_item = self._first_item
        else:
            self._current_item = self._current_item.next_item
        return self._current_item.data

    def previous_track(self) -> Composition:
        """Go to previous track. Loops back to last after first."""
        if self._current_item is None:
            if self._first_item is None:
                raise ValueError("Playlist is empty")
            self._current_item = self._first_item
        else:
            self._current_item = self._current_item.previous_item
        return self._current_item.data