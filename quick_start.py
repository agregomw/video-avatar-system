#!/usr/bin/env python3
"""
Quick Start Guide - Interactive Setup
"""

from pathlib import Path
import sys

print("=" * 70)
print("🎬 VIDEO AVATAR SYSTEM - QUICK START GUIDE")
print("=" * 70)
print()

print("Welcome! Let's get you set up to create your first avatar video.")
print()

# Check what's already done
photo_exists = len(list(Path('data/face_images').glob('*.jpg'))) > 0
video_exists = len(list(Path('data/reference_videos').glob('*.mp4'))) > 0
voice_exists = len(list(Path('data/voice_samples').glob('*.wav'))) > 0
sadtalker_exists = Path('models/SadTalker').exists()
wav2lip_exists = Path('models/Wav2Lip').exists()

print("📊 Current Status:")
print("-" * 70)
print(f"  {'✓' if photo_exists else '✗'} Reference photo in data/face_images/")
print(f"  {'✓' if video_exists else '✗'} Reference video in data/reference_videos/")
print(f"  {'✓' if voice_exists else '✗'} Voice samples in data/voice_samples/")
print(f"  {'✓' if sadtalker_exists else '✗'} SadTalker model installed")
print(f"  {'✓' if wav2lip_exists else '✗'} Wav2Lip model installed")
print()

# Determine what needs to be done
needs_photo = not photo_exists and not video_exists
needs_models = not sadtalker_exists and not wav2lip_exists

if needs_photo and needs_models:
    priority = "both"
elif needs_photo:
    priority = "photo"
elif needs_models:
    priority = "models"
else:
    priority = "ready"

if priority == "ready":
    print("🎉 Great! You're ready to generate videos!")
    print()
    print("Run this command:")
    print("  python scripts/generate_video.py \\")
    print("      --script examples/sample_script.txt \\")
    
    if photo_exists:
        photos = list(Path('data/face_images').glob('*.jpg'))
        print(f"      --reference-image {photos[0]} \\")
        print("      --method sadtalker \\")
    else:
        videos = list(Path('data/reference_videos').glob('*.mp4'))
        print(f"      --reference-video {videos[0]} \\")
        print("      --method wav2lip \\")
    
    print("      --output output/my_video.mp4")
    
elif priority == "photo":
    print("🎯 Next Step: Add Your Reference Photo or Video")
    print("-" * 70)
    print()
    print("EASIEST METHOD - Use a Photo:")
    print("  1. Take or find a professional headshot photo")
    print("  2. Requirements:")
    print("     - Front-facing, looking at camera")
    print("     - Good lighting (no harsh shadows)")
    print("     - Neutral expression or slight smile")
    print("     - High resolution (720p+)")
    print()
    print("  3. Save it as: data/face_images/portrait.jpg")
    print()
    print("  From Windows PowerShell:")
    print('     copy "C:\\path\\to\\photo.jpg" "\\\\wsl.localhost\\Ubuntu\\home\\mikeg\\data\\face_images\\portrait.jpg"')
    print()
    print("  Or open folder and drag-drop:")
    print("     explorer.exe \\\\wsl.localhost\\Ubuntu\\home\\mikeg\\data\\face_images\\")
    print()
    
elif priority == "models":
    print("🎯 Next Step: Install Face Animation Models")
    print("-" * 70)
    print()
    print("Choose one method:")
    print()
    print("METHOD 1: SadTalker (for photos) - RECOMMENDED")
    print("  cd /home/mikeg/models")
    print("  git clone https://github.com/OpenTalker/SadTalker.git")
    print("  cd SadTalker")
    print("  bash scripts/download_models.sh")
    print()
    print("METHOD 2: Wav2Lip (for videos)")
    print("  cd /home/mikeg/models")
    print("  git clone https://github.com/Rudrabha/Wav2Lip.git")
    print("  # Then download checkpoint from GitHub releases")
    print()
    
else:  # both
    print("🎯 You Need Two Things:")
    print("-" * 70)
    print()
    print("1️⃣  FIRST: Add Your Photo (5 minutes)")
    print("   - Take a professional headshot")
    print("   - Save as: data/face_images/portrait.jpg")
    print("   - Open folder: explorer.exe \\\\wsl.localhost\\Ubuntu\\home\\mikeg\\data\\face_images\\")
    print()
    print("2️⃣  SECOND: Install Face Animation (10-15 minutes)")
    print("   - Choose SadTalker (for photos) or Wav2Lip (for videos)")
    print("   - See RECORDING_GUIDE.md for detailed instructions")
    print()

print()
print("=" * 70)
print("📚 Helpful Resources:")
print("  - RECORDING_GUIDE.md  - How to record/add your materials")
print("  - README.md           - Complete documentation")
print("  - TEST_SUMMARY.md     - Quick start summary")
print("=" * 70)
print()

# Provide immediate next action
if not photo_exists and not video_exists:
    print("🎬 IMMEDIATE ACTION: Open photo folder and add portrait.jpg")
    print("   explorer.exe \\\\wsl.localhost\\Ubuntu\\home\\mikeg\\data\\face_images\\")
