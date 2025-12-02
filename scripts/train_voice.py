#!/usr/bin/env python3
"""
Train Voice Model Script
Fine-tune voice model on your custom voice samples
"""

import os
import sys
import argparse
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from voice_cloner import VoiceCloner
from config import load_config

print("🎙️  Voice Model Training")
print("=" * 60)

def main():
    parser = argparse.ArgumentParser(description='Train a custom voice model')
    parser.add_argument('--input', required=True, help='Path to voice sample file or directory')
    parser.add_argument('--output', required=True, help='Output model directory')
    parser.add_argument('--epochs', type=int, default=1000, help='Number of training epochs')
    parser.add_argument('--batch-size', type=int, default=32, help='Batch size')
    parser.add_argument('--config', help='Path to config file')
    
    args = parser.parse_args()
    
    # Load configuration
    config = load_config(args.config)
    
    # Check input path
    input_path = Path(args.input)
    if not input_path.exists():
        print(f"❌ Error: Input path not found: {input_path}")
        return
    
    # Collect audio files
    if input_path.is_file():
        audio_files = [input_path]
    else:
        audio_files = list(input_path.glob('*.wav')) + list(input_path.glob('*.mp3'))
    
    if not audio_files:
        print(f"❌ Error: No audio files found in {input_path}")
        return
    
    print(f"\n📂 Found {len(audio_files)} audio file(s)")
    for f in audio_files:
        size_mb = f.stat().st_size / (1024 * 1024)
        print(f"  - {f.name} ({size_mb:.2f} MB)")
    
    # Calculate total duration (estimate)
    total_size = sum(f.stat().st_size for f in audio_files)
    estimated_duration = total_size / (22050 * 2 * 60)  # Rough estimate in minutes
    print(f"\n⏱️  Estimated total duration: {estimated_duration:.1f} minutes")
    
    if estimated_duration < 5:
        print("\n⚠️  Warning: Less than 5 minutes of audio detected!")
        print("   Recommended: 10-30 minutes for good quality")
        print("   Continue anyway? (y/n)")
        if input().lower() != 'y':
            print("Training cancelled.")
            return
    
    # Create output directory
    output_path = Path(args.output)
    output_path.mkdir(parents=True, exist_ok=True)
    
    print(f"\n🎯 Training configuration:")
    print(f"  Input: {input_path}")
    print(f"  Output: {output_path}")
    print(f"  Epochs: {args.epochs}")
    print(f"  Batch size: {args.batch_size}")
    
    print("\n⚠️  NOTE: This is a placeholder script!")
    print("=" * 60)
    print("\nFor voice cloning training, you have these options:")
    print("\n1. Coqui TTS (Open Source):")
    print("   - Requires Python 3.9-3.11")
    print("   - Install: pip install TTS")
    print("   - Train: tts-cli --model_name your_model --train")
    
    print("\n2. ElevenLabs API (Commercial):")
    print("   - Sign up at elevenlabs.io")
    print("   - Upload voice samples via web interface")
    print("   - Get voice_id for use in scripts")
    
    print("\n3. Local fine-tuning:")
    print("   - Use TTS library with custom dataset")
    print("   - Follow Coqui TTS fine-tuning guide")
    print("   - Requires GPU for reasonable training time")
    
    print("\n💡 Quick start with ElevenLabs:")
    print("  1. pip install elevenlabs")
    print("  2. Sign up and get API key")
    print("  3. Use web interface to clone voice")
    print("  4. Update .env with API key and voice_id")
    
    print("\n" + "=" * 60)
    print("For now, you can:")
    print("  - Use default TTS voices")
    print("  - Sign up for ElevenLabs")
    print("  - Set up Python 3.11 for Coqui TTS training")
    print("=" * 60)


if __name__ == '__main__':
    main()
