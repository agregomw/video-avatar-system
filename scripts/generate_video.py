#!/usr/bin/env python3
"""
Generate Video Script
Main script to generate a complete video with cloned voice and animated avatar
"""

import os
import sys
import argparse
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from voice_cloner import VoiceCloner
from face_animator import FaceAnimator
from video_generator import VideoGenerator
from config import load_config


def main():
    parser = argparse.ArgumentParser(description='Generate video with voice clone and face animation')
    parser.add_argument('--script', required=True, help='Path to text script file')
    parser.add_argument('--reference-image', help='Path to reference face image (for SadTalker)')
    parser.add_argument('--reference-video', help='Path to reference video (for Wav2Lip)')
    parser.add_argument('--output', required=True, help='Output video path')
    parser.add_argument('--method', choices=['wav2lip', 'sadtalker'], default='sadtalker',
                        help='Animation method to use')
    parser.add_argument('--voice-model', help='Path to trained voice model (optional)')
    parser.add_argument('--config', help='Path to config file')
    
    # New options for custom script generation
    parser.add_argument('--voice-engine', choices=['gtts', 'coqui', 'elevenlabs'], 
                        default='gtts', help='Voice synthesis engine')
    parser.add_argument('--language', default='en', help='Language code (en, es, fr, etc.)')
    parser.add_argument('--speed', type=float, default=1.0, help='Speech speed multiplier')
    parser.add_argument('--background-music', help='Add background music track')
    parser.add_argument('--music-volume', type=int, default=20, help='Background music volume (0-100)')
    
    args = parser.parse_args()
    
    # Load configuration
    config = load_config(args.config)
    
    # Read script
    with open(args.script, 'r', encoding='utf-8') as f:
        script_text = f.read()
    
    print("🎙️  Step 1: Generating speech from script...")
    voice_cloner = VoiceCloner(config)
    audio_path = voice_cloner.generate_speech(
        script_text,
        model_path=args.voice_model
    )
    print(f"✅ Audio generated: {audio_path}")
    
    print("\n🎬 Step 2: Animating face...")
    face_animator = FaceAnimator(config, method=args.method)
    
    if args.method == 'wav2lip':
        if not args.reference_video:
            raise ValueError("--reference-video is required for Wav2Lip method")
        animated_video = face_animator.animate_with_wav2lip(
            args.reference_video,
            audio_path
        )
    else:  # sadtalker
        if not args.reference_image:
            raise ValueError("--reference-image is required for SadTalker method")
        animated_video = face_animator.animate_with_sadtalker(
            args.reference_image,
            audio_path
        )
    
    print(f"✅ Face animation complete: {animated_video}")
    
    print("\n🎥 Step 3: Finalizing video...")
    video_gen = VideoGenerator(config)
    final_video = video_gen.finalize_video(
        animated_video,
        audio_path,
        args.output
    )
    
    print(f"\n✨ Video generation complete!")
    print(f"📹 Output: {final_video}")
    print(f"📊 File size: {os.path.getsize(final_video) / (1024*1024):.2f} MB")


if __name__ == '__main__':
    main()
