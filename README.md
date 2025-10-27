# FM Goal Musics

A Python application that allows you to play music files using keyboard shortcuts. Perfect for Football Manager players who want quick access to their goal celebration music!

## Features

- 🎵 **Keyboard Shortcuts**: Play music using Cmd+number keys (Cmd+1, Cmd+2, etc.)
- 🔄 **Auto-Conversion**: Automatically converts MP3, FLAC, OGG, M4A, and AAC files to WAV format
- ⏯️ **Playback Control**: Pause, resume, and restart tracks with the same shortcut
- 📁 **Organized Storage**: Keeps converted files in a separate `wav_musics` folder
- 🚀 **Easy Setup**: Auto-installs required Python packages

## Requirements

- Python 3.6 or higher
- FFmpeg (for audio conversion)
- macOS (uses Cmd key shortcuts)

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/Mcahitcali/FMGoalMusics.git
   cd FMGoalMusics
   ```

2. Install FFmpeg (required for audio conversion):
   ```bash
   # Using Homebrew
   brew install ffmpeg
   
   # Or download from https://ffmpeg.org/
   ```

3. Install Python packages:
   ```bash
   pip install -r requirements.txt
   ```
   *Note: The application will auto-install missing packages on first run.*

## Usage

1. **Add Music**: Place your audio files in the `musics/` folder
   - Supported formats: MP3, FLAC, OGG, M4A, AAC, WAV
   - Files will be automatically converted to WAV format

2. **Run the Application**:
   ```bash
   python index.py
   ```

3. **Use Keyboard Shortcuts**:
   - `Cmd+1`: Play first song
   - `Cmd+2`: Play second song
   - `Cmd+3`: Play third song
   - And so on...
   - Press the same shortcut again to pause/resume
   - Press again after song finishes to restart

## File Structure

```
FMGoalMusics/
├── index.py              # Main application
├── requirements.txt      # Python dependencies
├── README.md            # This file
├── .gitignore           # Git ignore rules
├── musics/              # Your original music files
└── wav_musics/          # Converted WAV files (auto-generated)
```

## How It Works

1. The application scans the `musics/` folder for audio files
2. Files are sorted alphabetically and converted to WAV format if needed
3. Each file gets assigned a Cmd+number shortcut based on its position
4. Use the shortcuts to play, pause, resume, or restart tracks

## Troubleshooting

- **FFmpeg not found**: Make sure FFmpeg is installed and in your PATH
- **Permission denied**: Try running with `python3` instead of `python`
- **No sound**: Check your system volume and audio output settings
- **Keyboard shortcuts not working**: Make sure the application window has focus

## Dependencies

- `pynput`: For keyboard input monitoring
- `pygame`: For audio playback
- `ffmpeg`: For audio format conversion (system dependency)

## License

This project is open source. Feel free to contribute or report issues!

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

---

**Perfect for Football Manager players who want instant goal celebration music!** ⚽🎵
