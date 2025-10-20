"""Simple GUI music player using pygame — playlist shown in window."""

import sys
import os
from typing import List, Optional
import pygame
from playlist import PlayList
from composition import Composition

pygame.init()
pygame.mixer.init()

SUPPORTED_FORMATS = {'.mp3', '.wav', '.ogg', '.m4a', '.flac'}


def get_audio_files(directory: str = "music") -> List[Composition]:
    """Get all audio files from directory and create Composition objects."""
    compositions = []
    if not os.path.exists(directory):
        print(f"Directory '{directory}' not found. Creating empty playlist.")
        return compositions
    for filename in os.listdir(directory):
        file_ext = os.path.splitext(filename)[1].lower()
        if file_ext in SUPPORTED_FORMATS:
            name_without_ext = os.path.splitext(filename)[0]
            if ' - ' in name_without_ext:
                artist, title = name_without_ext.split(' - ', 1)
            else:
                artist = "Unknown Artist"
                title = name_without_ext
            file_path = os.path.join(directory, filename)
            composition = Composition(title, artist, file_path)
            compositions.append(composition)
    return compositions


DEMO_TRACKS = get_audio_files("music")

if not DEMO_TRACKS:
    DEMO_TRACKS = [
        Composition("Bohemian Rhapsody", "Queen"),
        Composition("Imagine", "John Lennon"),
        Composition("Blinding Lights", "The Weeknd"),
        Composition("Smells Like Teen Spirit", "Nirvana"),
    ]
    print("No audio files found in 'music' folder. Using demo tracks without audio.")

playlists: List[PlayList] = []
current_playlist: Optional[PlayList] = None
playlist_lines: List[str] = []
current_sound: Optional[pygame.mixer.Sound] = None


def draw_text(text: str, pos_x: int, pos_y: int, color=(0, 0, 0)) -> None:
    """Draw text on the Pygame screen."""
    font = pygame.font.SysFont('Arial', 20)
    screen = pygame.display.get_surface()
    screen.blit(font.render(text, True, color), (pos_x, pos_y))


def draw_title(text: str, pos_x: int, pos_y: int, color=(0, 0, 0)) -> None:
    """Draw title text."""
    font = pygame.font.SysFont('Arial', 30)
    screen = pygame.display.get_surface()
    screen.blit(font.render(text, True, color), (pos_x, pos_y))


def stop_current_playback() -> None:
    """Stop currently playing audio."""
    global current_sound
    if pygame.mixer.get_busy():
        pygame.mixer.stop()
    current_sound = None


def play_composition(composition: Composition) -> None:
    """Play composition audio file."""
    global current_sound

    stop_current_playback()

    if composition.has_audio():
        try:
            current_sound = pygame.mixer.Sound(composition.get_file_path())
            current_sound.play()
            print(f"▶ Now playing: {composition.title} – {composition.artist}")
        except pygame.error as error:
            print(f"Error playing {composition.title}: {error}")
            print(f"File path: {composition.get_file_path()}")
    else:
        print(f"No audio file for: {composition.title} – {composition.artist}")


def handle_key_1() -> None:
    """Create new playlist."""
    global current_playlist, playlists
    playlist = PlayList()
    for track in DEMO_TRACKS:
        playlist.append(track)
    playlists.append(playlist)
    current_playlist = playlist
    print("Playlist created.")


def handle_key_2() -> None:
    """Remove current playlist."""
    global current_playlist, playlists
    stop_current_playback()
    if current_playlist in playlists:
        playlists.remove(current_playlist)
        current_playlist = playlists[-1] if playlists else None
        print("Playlist removed.")
    else:
        print("No playlist.")


def handle_key_3() -> None:
    """Add demo track."""
    if current_playlist:
        new_track = Composition("New Song", "Demo")
        current_playlist.append(new_track)
        print("Track added.")


def handle_key_4() -> None:
    """Remove first track."""
    if current_playlist and len(current_playlist) > 0:
        try:
            first = current_playlist[0]
            if current_playlist.current == first:
                stop_current_playback()
            current_playlist.remove(first)
            print("First track removed.")
        except ValueError as error:
            print("Error:", error)


def handle_key_5() -> None:
    """Move last track to front."""
    if current_playlist and len(current_playlist) >= 2:
        try:
            last = current_playlist.last()
            current_playlist.remove(last)
            current_playlist.append_left(last)
            print("Moved last to front.")
        except ValueError as error:
            print("Move error:", error)


def handle_key_6() -> None:
    """Play current track."""
    if current_playlist:
        if current_playlist.current is None:
            current_playlist.next_track()
        play_composition(current_playlist.current)


def handle_key_7() -> None:
    """Next track."""
    if current_playlist:
        track = current_playlist.next_track()
        play_composition(track)


def handle_key_8() -> None:
    """Previous track."""
    if current_playlist:
        track = current_playlist.previous_track()
        play_composition(track)


def handle_key_9() -> None:
    """Update on-screen playlist."""
    global playlist_lines
    playlist_lines.clear()
    if current_playlist:
        for i, comp in enumerate(current_playlist):
            marker = "▶ " if comp == current_playlist.current else "  "
            audio_indicator = "🔊" if comp.has_audio() else "⏸"
            playlist_lines.append(
                f"{marker}{audio_indicator} {i+1}. {comp.title} – {comp.artist}"
            )
    else:
        playlist_lines.append("No playlist loaded")


def handle_key_0() -> None:
    """Stop playback."""
    stop_current_playback()
    print("Playback stopped")


def handle_events() -> bool:
    """Handle pygame events and return whether to continue running."""
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            return False
        if event.type == pygame.KEYDOWN:
            key_handlers = {
                pygame.K_1: handle_key_1,
                pygame.K_2: handle_key_2,
                pygame.K_3: handle_key_3,
                pygame.K_4: handle_key_4,
                pygame.K_5: handle_key_5,
                pygame.K_6: handle_key_6,
                pygame.K_7: handle_key_7,
                pygame.K_8: handle_key_8,
                pygame.K_9: handle_key_9,
                pygame.K_0: handle_key_0,
                pygame.K_q: lambda: False
            }
            handler = key_handlers.get(event.key)
            if handler:
                if handler() is False:  # For the 'q' key handler
                    return False
    return True


def draw_interface() -> None:
    """Draw the main interface."""
    screen = pygame.display.get_surface()
    screen.fill((255, 255, 255))

    draw_title("Music Player (Press keys 0-9, Q)", 20, 20)
    instructions = [
        "1. Create Playlist",
        "2. Remove Playlist",
        "3. Add Demo Track",
        "4. Remove First Track",
        "5. Move Last → Front",
        "6. Play Current",
        "7. Next Track",
        "8. Previous Track",
        "9. Show Playlist HERE",
        "0. Stop Playback",
        "Q. Quit"
    ]
    for i, line in enumerate(instructions):
        draw_text(line, 20, 80 + i * 30)

    if current_playlist:
        draw_text(f"Tracks: {len(current_playlist)}", 20, 400)
        if current_playlist.current:
            status = "🔊 Playing" if pygame.mixer.get_busy() else "⏸Stopped"
            draw_text(f"{current_playlist.current.title} {status}", 20, 430)
    else:
        draw_text("No playlist selected", 20, 400)

    audio_count = sum(1 for track in DEMO_TRACKS if track.has_audio())
    draw_text(f"files loaded:{audio_count}/{len(DEMO_TRACKS)}", 20, 460)

    pos_y = 490
    for line in playlist_lines[:6]:
        draw_text(line, 20, pos_y, (0, 60, 150))
        pos_y += 25


def main() -> None:
    """Main loop."""
    pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Music Player")
    clock = pygame.time.Clock()
    running = True

    while running:
        draw_interface()
        running = handle_events()
        pygame.display.flip()
        clock.tick(30)

    stop_current_playback()
    sys.exit()


if __name__ == "__main__":
    main()