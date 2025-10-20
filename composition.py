"""Module representing a musical composition."""

from typing import Any
import os

class Composition:
    """Represents a musical composition with title, artist and audio file."""

    def __init__(self, title: str, artist: str, file_path: str = None) -> None:
        """
        Initialize a composition.

        :param title: Title of the composition.
        :param artist: Artist of the composition.
        :param file_path: Path to audio file.
        """
        self.title = title
        self.artist = artist
        self.file_path = file_path

    def __repr__(self) -> str:
        """Return string representation."""
        return f"Composition(title='{self.title}', artist='{self.artist}')"

    def __eq__(self, other: Any) -> bool:
        """Check equality by title and artist."""
        if not isinstance(other, Composition):
            return NotImplemented
        return self.title == other.title and self.artist == other.artist

    def __hash__(self) -> int:
        """Hash based on title and artist."""
        return hash((self.title, self.artist))

    def get_file_path(self) -> str:
        """Get path to audio file."""
        return self.file_path

    def set_file_path(self, path: str) -> None:
        """Set audio file path."""
        self.file_path = path

    def has_audio(self) -> bool:
        """Check if composition has audio file."""
        return self.file_path is not None and os.path.exists(self.file_path)
    