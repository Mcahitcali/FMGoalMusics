import subprocess
import sys
import os
from pathlib import Path
import shutil

# Auto-install missing packages
REQUIRED_PACKAGES = ['pynput', 'pygame']

def install_packages():
    """Install missing packages automatically."""
    for package in REQUIRED_PACKAGES:
        try:
            __import__(package)
        except ImportError:
            print(f"📦 Installing {package}...")
            try:
                subprocess.check_call([sys.executable, '-m', 'pip', 'install', '--break-system-packages', package, '-q'])
                print(f"✓ {package} installed")
            except subprocess.CalledProcessError:
                print(f"✗ Failed to install {package}. Please run: pip3 install --break-system-packages {package}")
                sys.exit(1)

install_packages()

from pynput import keyboard
import pygame
import time

BASE_DIR = Path(__file__).resolve().parent
SOURCE_SONGS_FOLDER = BASE_DIR / "musics"
WAV_OUTPUT_FOLDER = BASE_DIR / "wav_musics"
SUPPORTED_FORMATS = {'.mp3', '.flac', '.ogg', '.m4a', '.aac'}

def convert_to_wav(input_path, output_path):
    """Convert audio file to WAV at the given output path."""
    if Path(output_path).exists():
        return output_path
    print(f"🔄 Converting {Path(input_path).name} -> {Path(output_path).name}...")
    try:
        subprocess.run([
            'ffmpeg', '-i', str(input_path), '-ar', '44100', '-ac', '2',
            str(output_path), '-y'
        ], capture_output=True, check=True)
        print(f"✓ Converted: {Path(output_path).name}")
        return output_path
    except Exception as e:
        print(f"✗ Error converting {Path(input_path).name}: {e}")
        return None

def load_songs():
    """Prepare WAV files in a separate folder and load them in a fixed order.
    Source audio: SOURCE_SONGS_FOLDER
    Output WAVs: WAV_OUTPUT_FOLDER (named as cmdN_basename.wav)
    Returns: (songs_dict, ordered_names)
    """
    songs = {}

    # Ensure folders exist
    if not SOURCE_SONGS_FOLDER.exists():
        SOURCE_SONGS_FOLDER.mkdir(parents=True, exist_ok=True)
        print(f"📁 Created {SOURCE_SONGS_FOLDER} folder")
    if not WAV_OUTPUT_FOLDER.exists():
        WAV_OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)
        print(f"📁 Created {WAV_OUTPUT_FOLDER} folder")

    # Gather source files
    source_files = []
    for file_path in SOURCE_SONGS_FOLDER.iterdir():
        if file_path.is_file():
            ext = file_path.suffix.lower()
            if ext == '.wav' or ext in SUPPORTED_FORMATS:
                source_files.append(file_path.name)

    # Sort deterministically
    source_files.sort(key=lambda x: x.lower())

    ordered_names = []

    # Create/copy/convert into WAV_OUTPUT_FOLDER with cmdN_ prefix
    for idx, file in enumerate(source_files, start=1):
        src_path = SOURCE_SONGS_FOLDER / file
        base = Path(file).stem
        output_name = f"cmd{idx}_{base}.wav"
        out_path = WAV_OUTPUT_FOLDER / output_name
        ext = Path(file).suffix.lower()

        if not Path(out_path).exists():
            if ext == '.wav':
                try:
                    shutil.copyfile(src_path, out_path)
                    print(f"✓ Copied: {output_name}")
                except Exception as e:
                    print(f"✗ Error copying {file}: {e}")
                    continue
            else:
                if convert_to_wav(src_path, out_path) is None:
                    continue

        # Load the sound
        try:
            songs[output_name] = pygame.mixer.Sound(str(out_path))
            ordered_names.append(output_name)
            print(f"🎵 Loaded: {output_name}")
        except Exception as e:
            print(f"✗ Error loading {output_name}: {e}")

    return songs, ordered_names

# Initialize
pygame.mixer.init()
print("\n🎵 Scanning and converting songs...\n")
songs, song_list = load_songs()

if not songs:
    print(f"⚠️  No songs found in {SOURCE_SONGS_FOLDER} folder")
    sys.exit(0)

print(f"\n✓ Ready! {len(songs)} song(s) loaded")
print("Keyboard shortcuts:")
for i, song_name in enumerate(song_list, 1):
    print(f"  Cmd+{i}: {song_name}")
pygame.mixer.set_num_channels(max(8, len(song_list) + 2))

# Track pressed keys
pressed_keys = set()
cmd_pressed = False
song_channels = {}
song_paused = {}
current_song = None
current_channel = None
current_paused = False

def on_press(key):
    global cmd_pressed, pressed_keys, song_channels, song_paused, current_song, current_channel, current_paused
    try:
        # Check for Cmd key
        if key == keyboard.Key.cmd or key == keyboard.Key.cmd_r:
            cmd_pressed = True
        # Check for number keys
        elif hasattr(key, 'char') and key.char and key.char.isdigit():
            if cmd_pressed and key.char in pressed_keys:
                return  # Already handled
            pressed_keys.add(key.char)
            if cmd_pressed:
                num = int(key.char)
                if 1 <= num <= len(song_list):
                    song_name = song_list[num - 1]
                    snd = songs[song_name]

                    # If the same song is active, toggle pause/resume or restart if finished
                    if current_song == song_name and current_channel is not None:
                        if current_paused:
                            current_channel.unpause()
                            current_paused = False
                            song_paused[song_name] = False
                            print(f"⏯️  Resumed: {song_name}")
                        elif current_channel.get_busy():
                            current_channel.pause()
                            current_paused = True
                            song_paused[song_name] = True
                            print(f"⏸️  Paused: {song_name}")
                        else:
                            # Finished playing previously; start from beginning
                            new_ch = snd.play()
                            current_channel = new_ch
                            song_channels[song_name] = new_ch
                            current_paused = False
                            song_paused[song_name] = False
                            print(f"▶️  Playing: {song_name}")
                    else:
                        # Different song requested: stop all and start this one from beginning
                        try:
                            pygame.mixer.stop()
                        except Exception:
                            pass
                        for k in list(song_paused.keys()):
                            song_paused[k] = False
                        new_ch = snd.play()
                        song_channels[song_name] = new_ch
                        song_paused[song_name] = False
                        current_song = song_name
                        current_channel = new_ch
                        current_paused = False
                        print(f"▶️  Playing: {song_name}")
    except AttributeError:
        pass

def on_release(key):
    global cmd_pressed, pressed_keys
    try:
        if key == keyboard.Key.cmd or key == keyboard.Key.cmd_r:
            cmd_pressed = False
            pressed_keys.clear()
        elif hasattr(key, 'char') and key.char:
            pressed_keys.discard(key.char)
    except AttributeError:
        pass

# Start listening
print("\n🎧 Listening for keyboard shortcuts... (Press Ctrl+C to exit)")
try:
    with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
        listener.join()
except KeyboardInterrupt:
    print("\n👋 Exiting...")
finally:
    try:
        pygame.mixer.stop()
        pygame.mixer.quit()
    except Exception:
        pass
