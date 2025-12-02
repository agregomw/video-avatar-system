#!/usr/bin/env python3
"""
Complete System Status Check
"""

import sys
import os
from pathlib import Path
from datetime import datetime

def check_mark(condition):
    return "✓" if condition else "✗"

print("=" * 70)
print("🎬 VIDEO AVATAR SYSTEM - STATUS REPORT")
print("=" * 70)
print(f"Report generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print()

# Environment Info
print("🔧 ENVIRONMENT")
print("-" * 70)
print(f"  Python version: {sys.version.split()[0]}")
print(f"  Platform: {sys.platform}")
print(f"  Working directory: {os.getcwd()}")
print()

# Directory Structure
print("📁 PROJECT STRUCTURE")
print("-" * 70)
directories = {
    'src': 'Core modules',
    'scripts': 'Utility scripts',
    'data': 'Training data',
    'data/voice_samples': 'Voice recordings',
    'data/face_images': 'Reference photos',
    'data/reference_videos': 'Reference videos',
    'models': 'AI models',
    'output': 'Generated videos',
    'examples': 'Example scripts',
    'config.yaml': 'Configuration',
    '.env': 'Environment variables'
}

for path, description in directories.items():
    p = Path(path)
    exists = p.exists()
    status = check_mark(exists)
    if p.is_dir() if exists else path.endswith('/'):
        count = len(list(p.glob('*'))) if exists and p.is_dir() else 0
        print(f"  {status} {path:<30} {description:<20} ({count} items)")
    else:
        print(f"  {status} {path:<30} {description}")
print()

# Core Modules
print("📦 CORE MODULES")
print("-" * 70)
modules = [
    'src/voice_cloner.py',
    'src/face_animator.py',
    'src/video_generator.py',
    'src/config.py'
]
for module in modules:
    exists = Path(module).exists()
    status = check_mark(exists)
    size = Path(module).stat().st_size if exists else 0
    print(f"  {status} {module:<30} ({size:,} bytes)")
print()

# Scripts
print("🛠️  UTILITY SCRIPTS")
print("-" * 70)
scripts = [
    'scripts/record_voice.py',
    'scripts/record_video.py',
    'scripts/train_voice.py',
    'scripts/generate_video.py'
]
for script in scripts:
    exists = Path(script).exists()
    status = check_mark(exists)
    print(f"  {status} {script}")
print()

# Python Packages
print("📚 INSTALLED PACKAGES")
print("-" * 70)
packages = [
    'yaml',
    'dotenv',
    'tqdm',
    'gtts',
    'pydub'
]

for pkg in packages:
    try:
        module = __import__(pkg)
        version = getattr(module, '__version__', 'installed')
        print(f"  ✓ {pkg:<20} {version}")
    except ImportError:
        print(f"  ✗ {pkg:<20} not installed")
print()

# Output Files
print("🎥 GENERATED OUTPUTS")
print("-" * 70)
output_dir = Path('output')
if output_dir.exists():
    files = list(output_dir.glob('*'))
    if files:
        for f in sorted(files):
            size = f.stat().st_size / 1024  # KB
            modified = datetime.fromtimestamp(f.stat().st_mtime)
            print(f"  ✓ {f.name:<30} {size:>8.2f} KB  {modified.strftime('%Y-%m-%d %H:%M')}")
    else:
        print("  (no files generated yet)")
else:
    print("  ✗ Output directory not found")
print()

# Next Steps
print("🚀 NEXT STEPS")
print("-" * 70)

# Check what's ready and what's needed
has_voice_samples = len(list(Path('data/voice_samples').glob('*.wav'))) > 0 if Path('data/voice_samples').exists() else False
has_face_images = len(list(Path('data/face_images').glob('*.jpg'))) > 0 if Path('data/face_images').exists() else False
has_reference_videos = len(list(Path('data/reference_videos').glob('*.mp4'))) > 0 if Path('data/reference_videos').exists() else False
has_models = Path('models/SadTalker').exists() or Path('models/Wav2Lip').exists()
has_output = len(list(Path('output').glob('*.mp3'))) > 0 if Path('output').exists() else False

steps = [
    (has_output, "✓ Basic voice generation tested"),
    (has_voice_samples, "Record voice samples (optional for advanced features)"),
    (has_face_images, "Add reference photo to data/face_images/"),
    (has_reference_videos, "Add reference video to data/reference_videos/ (optional)"),
    (has_models, "Install face animation models (SadTalker or Wav2Lip)"),
    (False, "Generate your first avatar video!")
]

for i, (done, step) in enumerate(steps, 1):
    marker = "✓" if done else " "
    print(f"  [{marker}] {i}. {step}")

print()
print("=" * 70)
print("💡 Quick Commands:")
print("  Test voice:    python test_voice.py")
print("  Generate video: python scripts/generate_video.py --help")
print("  Read docs:     cat README.md")
print("=" * 70)
