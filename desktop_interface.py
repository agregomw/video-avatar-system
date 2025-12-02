#!/usr/bin/env python3
"""
Simple Desktop Interface - No Web Browser Needed
Command-line menu system for Video Avatar
"""

import os
import sys
from pathlib import Path
import subprocess

def clear_screen():
    os.system('clear' if os.name != 'nt' else 'cls')

def show_header():
    print("=" * 70)
    print("🎬 VIDEO AVATAR SYSTEM - DESKTOP INTERFACE")
    print("=" * 70)
    print()

def show_status():
    """Show current system status"""
    photos = list(Path('data/face_images').glob('*.jpg')) + list(Path('data/face_images').glob('*.png'))
    videos = list(Path('data/reference_videos').glob('*.mp4'))
    voices = list(Path('data/voice_samples').glob('*.wav')) + list(Path('data/voice_samples').glob('*.mp3'))
    outputs = list(Path('output').glob('*.mp4'))
    
    print("📊 Current Status:")
    print("-" * 70)
    print(f"  📸 Photos:  {len(photos)} files")
    print(f"  🎥 Videos:  {len(videos)} files")
    print(f"  🎙️  Voice:   {len(voices)} files")
    print(f"  ✨ Output:  {len(outputs)} videos")
    print()
    
    if len(photos) > 0 or len(videos) > 0:
        print("  ✅ Ready to generate videos!")
    else:
        print("  ⚠️  Need photo or video to continue")
    print()

def main_menu():
    """Show main menu"""
    while True:
        clear_screen()
        show_header()
        show_status()
        
        print("📋 Main Menu:")
        print("-" * 70)
        print("  1. 📂 Open upload folders")
        print("  2. 📝 View professional script")
        print("  3. 🎥 Record video (requires webcam)")
        print("  4. 🎙️  Record voice (requires microphone)")
        print("  5. 🚀 Generate avatar video")
        print("  6. 📹 View generated videos")
        print("  7. 🌐 Launch web interface")
        print("  8. ℹ️  Help & Documentation")
        print("  9. ❌ Exit")
        print()
        
        choice = input("Enter your choice (1-9): ").strip()
        
        if choice == '1':
            open_folders()
        elif choice == '2':
            view_script()
        elif choice == '3':
            record_video()
        elif choice == '4':
            record_voice()
        elif choice == '5':
            generate_video()
        elif choice == '6':
            view_outputs()
        elif choice == '7':
            launch_web_ui()
        elif choice == '8':
            show_help()
        elif choice == '9':
            print("\n👋 Thank you for using Video Avatar System!")
            sys.exit(0)
        else:
            print("\n❌ Invalid choice. Press Enter to continue...")
            input()

def open_folders():
    """Open data folders in file explorer"""
    clear_screen()
    show_header()
    
    print("📂 Opening folders...")
    print()
    print("  1. Open face images folder")
    print("  2. Open reference videos folder")
    print("  3. Open voice samples folder")
    print("  4. Open output folder")
    print("  5. Back to main menu")
    print()
    
    choice = input("Enter your choice (1-5): ").strip()
    
    folders = {
        '1': 'data/face_images',
        '2': 'data/reference_videos',
        '3': 'data/voice_samples',
        '4': 'output'
    }
    
    if choice in folders:
        folder_path = Path(folders[choice])
        folder_path.mkdir(parents=True, exist_ok=True)
        
        # Open in file explorer
        if sys.platform == 'win32':
            os.system(f'explorer.exe "{folder_path.absolute()}"')
        else:
            os.system(f'xdg-open "{folder_path.absolute()}" 2>/dev/null || nautilus "{folder_path.absolute()}" 2>/dev/null')
        
        print(f"\n✅ Opened: {folder_path}")
        print("\n💡 Tip: Add your photo/video files to this folder")
        print("   - Photos: JPG or PNG")
        print("   - Videos: MP4")
        print("   - Voice: WAV or MP3")
        input("\nPress Enter to continue...")

def view_script():
    """Display the professional script"""
    clear_screen()
    show_header()
    
    script_file = Path('PROFESSIONAL_SCRIPT.md')
    
    if script_file.exists():
        print("📝 Opening professional script...")
        
        # Open in default editor
        if sys.platform == 'win32':
            os.system(f'notepad.exe "{script_file.absolute()}"')
        else:
            os.system(f'less "{script_file}" || cat "{script_file}"')
    else:
        print("❌ Script file not found: PROFESSIONAL_SCRIPT.md")
    
    input("\nPress Enter to continue...")

def record_video():
    """Record video using webcam"""
    clear_screen()
    show_header()
    
    print("🎥 Video Recording")
    print("-" * 70)
    print()
    print("This will record video from your webcam.")
    print()
    duration = input("Enter recording duration in seconds (default: 30): ").strip()
    
    if not duration:
        duration = "30"
    
    print(f"\n🎬 Starting recording for {duration} seconds...")
    print("💡 Read the professional script naturally")
    print("💡 Use natural hand gestures and expressions")
    print()
    
    result = os.system(f'python scripts/record_video.py --duration {duration}')
    
    if result == 0:
        print("\n✅ Video recorded successfully!")
    else:
        print("\n❌ Recording failed. Make sure opencv is installed:")
        print("   pip install opencv-python")
    
    input("\nPress Enter to continue...")

def record_voice():
    """Record voice using microphone"""
    clear_screen()
    show_header()
    
    print("🎙️  Voice Recording")
    print("-" * 70)
    print()
    print("This will record audio from your microphone.")
    print()
    duration = input("Enter recording duration in seconds (default: 60): ").strip()
    
    if not duration:
        duration = "60"
    
    print(f"\n🎙️  Starting recording for {duration} seconds...")
    print("💡 Read the professional script clearly")
    print("💡 Speak naturally and at a comfortable pace")
    print()
    
    result = os.system(f'python scripts/record_voice.py --duration {duration}')
    
    if result == 0:
        print("\n✅ Voice recorded successfully!")
    else:
        print("\n❌ Recording failed. Make sure pyaudio is installed:")
        print("   pip install pyaudio")
    
    input("\nPress Enter to continue...")

def generate_video():
    """Generate avatar video"""
    clear_screen()
    show_header()
    
    print("🚀 Generate Avatar Video")
    print("-" * 70)
    print()
    
    # Check for reference materials
    photos = list(Path('data/face_images').glob('*.jpg')) + list(Path('data/face_images').glob('*.png'))
    videos = list(Path('data/reference_videos').glob('*.mp4'))
    
    if not photos and not videos:
        print("❌ No reference photo or video found!")
        print()
        print("Please add a photo or video first:")
        print("  1. Go to Main Menu → Open folders")
        print("  2. Add a photo to data/face_images/")
        print("  3. Or add a video to data/reference_videos/")
        input("\nPress Enter to continue...")
        return
    
    # Get script
    print("Script options:")
    print("  1. Use example script")
    print("  2. Enter custom script")
    print("  3. Use script from file")
    print()
    
    script_choice = input("Choose option (1-3): ").strip()
    
    script_text = ""
    script_file = ""
    
    if script_choice == '1':
        script_file = "examples/sample_script.txt"
        if not Path(script_file).exists():
            print("❌ Example script not found!")
            input("\nPress Enter to continue...")
            return
    elif script_choice == '2':
        print("\nEnter your script (press Ctrl+D or Ctrl+Z when done):")
        print("-" * 70)
        try:
            lines = []
            while True:
                line = input()
                lines.append(line)
        except EOFError:
            script_text = '\n'.join(lines)
        
        # Save to temp file
        script_file = f"output/script_{Path('output').stat().st_mtime}.txt"
        with open(script_file, 'w') as f:
            f.write(script_text)
    else:
        script_file = input("Enter path to script file: ").strip()
        if not Path(script_file).exists():
            print(f"❌ Script file not found: {script_file}")
            input("\nPress Enter to continue...")
            return
    
    # Choose method
    if photos:
        ref_path = str(photos[0])
        method = "sadtalker"
        ref_type = "image"
    else:
        ref_path = str(videos[0])
        method = "wav2lip"
        ref_type = "video"
    
    output_file = f"output/video_{Path('output').stat().st_mtime}.mp4"
    
    print(f"\n🎬 Generating video...")
    print(f"   Script: {script_file}")
    print(f"   Reference: {ref_path}")
    print(f"   Method: {method}")
    print(f"   Output: {output_file}")
    print()
    
    cmd = f'python scripts/generate_video.py --script "{script_file}" --reference-{ref_type} "{ref_path}" --output "{output_file}" --method {method}'
    print(f"Running: {cmd}")
    print()
    
    result = os.system(cmd)
    
    if result == 0:
        print("\n✅ Video generated successfully!")
        print(f"📹 Output: {output_file}")
    else:
        print("\n❌ Generation failed!")
        print("\n💡 Make sure face animation models are installed:")
        print("   See README.md for installation instructions")
    
    input("\nPress Enter to continue...")

def view_outputs():
    """View generated videos"""
    clear_screen()
    show_header()
    
    print("📹 Generated Videos")
    print("-" * 70)
    print()
    
    outputs = list(Path('output').glob('*.mp4'))
    
    if not outputs:
        print("No videos generated yet.")
    else:
        print(f"Found {len(outputs)} video(s):")
        print()
        for i, video in enumerate(outputs, 1):
            size_mb = video.stat().st_size / (1024 * 1024)
            print(f"  {i}. {video.name} ({size_mb:.2f} MB)")
        
        print()
        print("Opening output folder...")
        
        # Open output folder
        if sys.platform == 'win32':
            os.system('explorer.exe "output"')
        else:
            os.system('xdg-open "output" 2>/dev/null || nautilus "output" 2>/dev/null')
    
    input("\nPress Enter to continue...")

def launch_web_ui():
    """Launch web interface"""
    clear_screen()
    show_header()
    
    print("🌐 Launching Web Interface")
    print("-" * 70)
    print()
    print("The web interface will start in a new terminal.")
    print()
    print("Access it at: http://127.0.0.1:8080")
    print()
    print("Press Ctrl+C in the web server terminal to stop it.")
    print()
    
    input("Press Enter to launch...")
    
    # Start web interface in background
    if sys.platform == 'win32':
        os.system('start cmd /k "wsl bash -c \'cd /home/mikeg && source venv/bin/activate && python web_interface.py\'"')
    else:
        os.system('python web_interface.py &')
    
    print("\n✅ Web interface launched!")
    print("   Open your browser to: http://127.0.0.1:8080")
    
    input("\nPress Enter to continue...")

def show_help():
    """Show help and documentation"""
    clear_screen()
    show_header()
    
    print("📚 Help & Documentation")
    print("-" * 70)
    print()
    print("Available documentation files:")
    print()
    print("  1. START_HERE.md - Complete overview")
    print("  2. WEB_UI_GUIDE.md - Web interface guide")
    print("  3. PROFESSIONAL_SCRIPT.md - Recording script")
    print("  4. RECORDING_GUIDE.md - Recording tips")
    print("  5. README.md - Technical documentation")
    print("  6. QUICK_START.txt - Visual guide")
    print()
    
    choice = input("Enter number to open (or press Enter to skip): ").strip()
    
    docs = {
        '1': 'START_HERE.md',
        '2': 'WEB_UI_GUIDE.md',
        '3': 'PROFESSIONAL_SCRIPT.md',
        '4': 'RECORDING_GUIDE.md',
        '5': 'README.md',
        '6': 'QUICK_START.txt'
    }
    
    if choice in docs:
        doc = docs[choice]
        if sys.platform == 'win32':
            os.system(f'notepad.exe "{doc}"')
        else:
            os.system(f'less "{doc}" || cat "{doc}"')
    
    input("\nPress Enter to continue...")

if __name__ == '__main__':
    try:
        main_menu()
    except KeyboardInterrupt:
        print("\n\n👋 Thank you for using Video Avatar System!")
        sys.exit(0)
