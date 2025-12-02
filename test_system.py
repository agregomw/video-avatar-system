#!/usr/bin/env python3
"""
Quick test script to verify the system is working
"""

import sys
import os
from pathlib import Path

print("🧪 Video Avatar System - Quick Test")
print("=" * 60)

# Check Python version
print(f"\n✓ Python version: {sys.version}")

# Check directory structure
dirs_to_check = ['src', 'data', 'models', 'output', 'scripts']
print("\n📁 Checking directory structure:")
for dir_name in dirs_to_check:
    dir_path = Path(dir_name)
    status = "✓" if dir_path.exists() else "✗"
    print(f"  {status} {dir_name}/")

# Check core modules
print("\n📦 Checking core modules:")
core_modules = [
    'src/voice_cloner.py',
    'src/face_animator.py', 
    'src/video_generator.py',
    'src/config.py'
]
for module in core_modules:
    module_path = Path(module)
    status = "✓" if module_path.exists() else "✗"
    print(f"  {status} {module}")

# Try importing required packages
print("\n📚 Checking Python packages:")
packages_to_test = [
    ('yaml', 'pyyaml'),
    ('dotenv', 'python-dotenv'),
]

for import_name, package_name in packages_to_test:
    try:
        __import__(import_name)
        print(f"  ✓ {package_name}")
    except ImportError:
        print(f"  ✗ {package_name} (not installed)")

print("\n" + "=" * 60)
print("✨ Basic system check complete!")
print("\n💡 Next steps:")
print("  1. Install TTS: pip install TTS")
print("  2. Create reference image in data/face_images/")
print("  3. Run: python scripts/generate_video.py")
