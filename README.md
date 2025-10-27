# FM Goal Musics

**The ultimate goal celebration music player for Football Manager players!**

Tired of missing the perfect moment to celebrate your goals? FM Goal Musics lets you play your favorite celebration tracks instantly using keyboard shortcuts while playing Football Manager. No more fumbling with music apps - just hit Cmd+1, Cmd+2, etc. and celebrate in style!

## What This Project Does

FM Goal Musics is a lightweight Python application that runs in the background and allows you to:
- Play custom goal celebration music with simple keyboard shortcuts
- Automatically convert any audio format (MP3, FLAC, OGG, M4A, AAC) to the optimal format
- Organize your music collection with numbered shortcuts for easy access
- Control playback (play, pause, resume, restart) without leaving Football Manager

## Features & Benefits

### 🎮 **Perfect for Gaming**
- **Non-intrusive**: Runs quietly in the background while you play
- **Instant Access**: No alt-tabbing needed - music plays with a single key combination
- **Smart Playback**: Pause/resume or restart tracks with the same shortcut
- **Multiple Tracks**: Support for unlimited celebration songs

### 🎵 **Audio Management**
- **Universal Support**: Works with MP3, FLAC, OGG, M4A, AAC, and WAV files
- **Auto-Conversion**: Automatically converts files to optimal WAV format
- **Organized Storage**: Keeps original files separate from converted versions
- **Alphabetical Ordering**: Songs are automatically sorted and numbered

### 🚀 **User-Friendly**
- **Zero Configuration**: Just drop your music files and run
- **Auto-Installation**: Automatically installs required Python packages
- **Clear Feedback**: Shows exactly which songs are loaded and their shortcuts
- **Safe Exit**: Clean shutdown with Ctrl+C

## Installation (Made Simple)

### Step 1: Download the Project
1. Click the green "Code" button on GitHub and select "Download ZIP"
2. Extract the ZIP file to your Desktop or any folder you prefer
3. Open the extracted folder (it should be named "FMGoalMusics")

### Step 2: Install Python (if you don't have it)
1. Go to https://www.python.org/downloads/
2. Download the latest Python version for Mac
3. Run the installer and make sure to check "Add Python to PATH"
4. **Important**: During installation, you may need to enter your computer password

### Step 3: Install FFmpeg (for audio conversion)
1. Open Terminal (press Cmd+Space, type "Terminal", press Enter)
2. Copy and paste this command, then press Enter:
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```
3. After Homebrew installs, paste this command:
   ```bash
   brew install ffmpeg
   ```

### Step 4: Install the Application
1. Open Terminal
2. Navigate to the FMGoalMusics folder (replace "YourUsername" with your actual username):
   ```bash
   cd /Users/YourUsername/Desktop/FMGoalMusics
   ```
3. Install the required packages:
   ```bash
   pip3 install -r requirements.txt
   ```
   *Note: If this gives an error, try: `pip3 install --user -r requirements.txt`*

**That's it! You're ready to celebrate your goals!** ⚽

## How to Use It

### Adding Your Music
1. Open the FMGoalMusics folder
2. Double-click to open the "musics" folder
3. Copy your favorite celebration songs into this folder
   - Supported formats: MP3, FLAC, OGG, M4A, AAC, WAV
   - Examples: goal anthems, celebration songs, victory tunes

### Running the Application
1. Open Terminal
2. Navigate to the FMGoalMusics folder:
   ```bash
   cd /Users/YourUsername/Desktop/FMGoalMusics
   ```
3. Start the application:
   ```bash
   python3 index.py
   ```
4. You'll see a list of loaded songs with their keyboard shortcuts
5. **Keep this window open** - the application needs to run in the background

### Playing Music in Football Manager
1. Start Football Manager and begin your match
2. When you score a goal, use these shortcuts:
   - **Cmd+1**: Play your first celebration song
   - **Cmd+2**: Play your second celebration song
   - **Cmd+3**: Play your third celebration song
   - And so on... (up to as many songs as you have)

### Playback Controls
- **First press**: Plays the song
- **Second press**: Pauses the song
- **Third press**: Resumes from where you paused
- **After song ends**: Press again to restart from beginning

### Pro Tips
- Songs are automatically sorted alphabetically
- The first song alphabetically becomes Cmd+1, second becomes Cmd+2, etc.
- Name your songs like "01 Goal Anthem.mp3", "02 Victory Song.mp3" to control the order
- The application will automatically convert your songs to the best format for instant playback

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

## Troubleshooting

### 🔧 **Common Issues & Solutions**

#### "Python not found" or "python3: command not found"
**Problem**: Python isn't installed or not in your system PATH
**Solution**: 
1. Install Python from https://www.python.org/downloads/
2. Make sure to check "Add Python to PATH" during installation
3. Restart Terminal after installation

#### "pip3: command not found"
**Problem**: pip3 isn't installed with Python
**Solution**: 
1. Try using `pip` instead of `pip3`
2. If that doesn't work, reinstall Python and ensure pip is included
3. Alternative: `python3 -m pip install -r requirements.txt`

#### "Permission denied" errors
**Problem**: Your system doesn't allow installing packages globally
**Solution**: 
1. Use the `--user` flag: `pip3 install --user -r requirements.txt`
2. Or try: `pip3 install --break-system-packages -r requirements.txt`
3. If all else fails, use a virtual environment

#### "FFmpeg not found" or conversion errors
**Problem**: FFmpeg isn't installed or not in your PATH
**Solution**: 
1. Install Homebrew first (see Step 3 in Installation)
2. Then install FFmpeg: `brew install ffmpeg`
3. Restart Terminal after installation
4. Verify installation: `ffmpeg -version`

#### "No songs found" message
**Problem**: No music files in the musics folder
**Solution**: 
1. Make sure you have audio files in the `musics/` folder
2. Check that files have supported extensions (.mp3, .flac, .ogg, .m4a, .aac, .wav)
3. Ensure the folder is named exactly "musics" (not "music" or "songs")

#### Keyboard shortcuts not working
**Problem**: Music doesn't play when you press Cmd+number
**Solution**: 
1. Make sure the Terminal window with the running application is still open
2. Try clicking on the Terminal window to give it focus
3. Check that you're pressing Cmd (⌘) key, not Ctrl or Alt
4. Make sure Football Manager isn't blocking global keyboard shortcuts

#### No sound playing
**Problem**: Application runs but no audio comes out
**Solution**: 
1. Check your system volume is up and not muted
2. Check your audio output device (headphones, speakers)
3. Try playing the converted WAV files directly from the `wav_musics/` folder
4. Restart the application

#### Application crashes or freezes
**Problem**: The application stops responding
**Solution**: 
1. Press Ctrl+C in Terminal to force quit
2. Check if any of your music files are corrupted
3. Try removing problematic files from the musics folder
4. Restart the application

### 🚨 **Error Messages Explained**

| Error Message | What It Means | How to Fix |
|---------------|---------------|------------|
| `ImportError: No module named 'pynput'` | Missing Python package | Run: `pip3 install pynput` |
| `ImportError: No module named 'pygame'` | Missing Python package | Run: `pip3 install pygame` |
| `ffmpeg: command not found` | FFmpeg not installed | Install Homebrew, then `brew install ffmpeg` |
| `Permission denied` | System security blocking installation | Use `--user` flag or `sudo` (advanced) |
| `No songs found` | Empty music folder | Add audio files to `musics/` folder |

## Technical Details

### 🛠️ **How It Works Under the Hood**

1. **File Scanning**: The application scans the `musics/` folder for audio files
2. **Format Conversion**: Non-WAV files are converted to WAV format using FFmpeg
3. **Sound Loading**: All WAV files are loaded into memory using pygame
4. **Keyboard Monitoring**: The pynput library monitors for Cmd+number key combinations
5. **Playback Control**: pygame.mixer handles audio playback with channel management

### 📋 **System Requirements**

**Minimum Requirements:**
- macOS 10.12 or later
- Python 3.6 or higher
- 100MB free disk space (for converted files)
- 2GB RAM (recommended)

**Recommended Setup:**
- macOS 11.0 or later
- Python 3.9 or higher
- SSD storage for faster file access
- 4GB+ RAM

### 🔌 **Dependencies Explained**

| Package | Purpose | Version Used |
|---------|---------|--------------|
| `pynput` | Keyboard input monitoring | Latest |
| `pygame` | Audio playback engine | Latest |
| `ffmpeg` | Audio format conversion | System dependency |

### 📁 **File Management**

- **Original Files**: Stored in `musics/` folder (untouched)
- **Converted Files**: Stored in `wav_musics/` folder with `cmdN_` prefix
- **Naming Convention**: `cmd1_songname.wav`, `cmd2_songname.wav`, etc.
- **Automatic Cleanup**: Old converted files are reused when possible

### ⚡ **Performance Notes**

- Songs are pre-loaded into memory for instant playback
- Conversion only happens once per file (cached in wav_musics/)
- Supports up to 8 simultaneous audio channels
- Minimal CPU usage when idle (keyboard monitoring only)

## Advanced Usage

### 🎛️ **Customization Options**

#### Changing Keyboard Shortcuts
Currently, the application uses Cmd+number keys. To modify this:
1. Edit `index.py` in a text editor
2. Find the keyboard detection code (around line 138)
3. Modify the key combinations as needed
4. Restart the application

#### Using Different Audio Formats
The application automatically converts to WAV for optimal performance, but you can:
- Add support for additional formats by modifying the `SUPPORTED_FORMATS` variable
- Change output quality by adjusting FFmpeg parameters in the `convert_to_wav` function

#### Running on Startup
To have the application start automatically:
1. Open System Preferences → Users & Groups → Login Items
2. Click the + button and add the `index.py` file
3. Or create a shell script that runs the application

### 🐛 **Debug Mode**

To see detailed logging:
1. Run the application with verbose output:
   ```bash
   python3 -v index.py
   ```
2. Check the console for conversion progress and error details
3. Monitor the `wav_musics/` folder for converted files

## FAQ

**Q: Can I use this on Windows?**
A: Currently, this version is designed for macOS with Cmd key shortcuts. A Windows version could be created by modifying the keyboard detection.

**Q: How many songs can I add?**
A: There's no hard limit, but performance may decrease with very large libraries (100+ songs).

**Q: Can I use this while playing other games?**
A: Yes! The application works with any game or application, not just Football Manager.

**Q: Will this slow down my computer?**
A: No, the application is very lightweight and uses minimal resources when idle.

**Q: Can I change the volume?**
A: Volume is controlled by your system volume. The application plays at full system volume.

## Contributing

Found a bug or have a feature idea? We'd love your help!

1. **Report Issues**: Open an issue on GitHub with details about the problem
2. **Feature Requests**: Suggest new features or improvements
3. **Code Contributions**: 
   - Fork the repository
   - Create a feature branch
   - Make your changes
   - Test thoroughly
   - Submit a pull request

## License

This project is open source and available under the MIT License. Feel free to use, modify, and distribute as needed!

---

**Ready to celebrate your goals in style? Get FM Goal Musics now!** ⚽🎵🏆

*Made with ❤️ for Football Manager players by the community*
