"""
Record Voice Samples Script
Record audio samples for voice cloning training
"""
import os
import sys
import pyaudio
import wave
from pathlib import Path
from datetime import datetime

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))
from src.config import config

# Audio recording parameters
CHUNK = 1024
FORMAT = pyaudio.paInt16
CHANNELS = 1
RATE = 22050
RECORD_SECONDS = 10

def record_audio(output_path: str, duration: int = RECORD_SECONDS):
    """Record audio from microphone"""
    audio = pyaudio.PyAudio()
    
    print(f"\n🎤 Recording {duration} seconds of audio...")
    print("Speak clearly into your microphone!")
    print("3...")
    import time
    time.sleep(1)
    print("2...")
    time.sleep(1)
    print("1...")
    time.sleep(1)
    print("Recording NOW!\n")
    
    stream = audio.open(
        format=FORMAT,
        channels=CHANNELS,
        rate=RATE,
        input=True,
        frames_per_buffer=CHUNK
    )
    
    frames = []
    
    for i in range(0, int(RATE / CHUNK * duration)):
        data = stream.read(CHUNK)
        frames.append(data)
        
        # Progress indicator
        if i % 10 == 0:
            print(".", end="", flush=True)
    
    print("\n✅ Recording complete!\n")
    
    stream.stop_stream()
    stream.close()
    audio.terminate()
    
    # Save to WAV file
    wf = wave.open(output_path, 'wb')
    wf.setnchannels(CHANNELS)
    wf.setsampwidth(audio.get_sample_size(FORMAT))
    wf.setframerate(RATE)
    wf.writeframes(b''.join(frames))
    wf.close()
    
    print(f"Saved to: {output_path}")

def main():
    """Main recording function"""
    print("="*60)
    print("Voice Sample Recording Tool")
    print("="*60)
    print("\nThis tool will help you record voice samples for training.")
    print("For best results:")
    print("  - Record in a quiet environment")
    print("  - Speak naturally and clearly")
    print("  - Record 5-10 samples of different sentences")
    print("  - Each sample should be 10-30 seconds")
    print()
    
    # Get output directory
    voice_dir = Path(config.get('paths.voice_samples'))
    voice_dir.mkdir(parents=True, exist_ok=True)
    
    print(f"Samples will be saved to: {voice_dir}\n")
    
    # Sample sentences to read
    sample_texts = [
        "Hello, my name is [Your Name] and I'm excited to apply for this position.",
        "I have extensive experience in software development and team collaboration.",
        "Thank you for considering my application. I look forward to hearing from you.",
        "My skills include Python programming, machine learning, and data analysis.",
        "I'm passionate about solving complex problems and delivering high-quality results."
    ]
    
    num_samples = int(input("How many samples would you like to record? (5-10 recommended): "))
    
    for i in range(num_samples):
        print(f"\n--- Sample {i+1}/{num_samples} ---")
        
        if i < len(sample_texts):
            print(f"Suggested text: \"{sample_texts[i]}\"")
        else:
            print("Speak naturally about your experience, skills, or interests.")
        
        input("\nPress ENTER when ready to record...")
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = voice_dir / f"sample_{timestamp}.wav"
        
        try:
            record_audio(str(output_path), duration=15)
        except Exception as e:
            print(f"Error recording: {e}")
            continue
        
        if i < num_samples - 1:
            continue_recording = input("\nContinue to next sample? (y/n): ")
            if continue_recording.lower() != 'y':
                break
    
    print("\n" + "="*60)
    print("Recording session complete!")
    print(f"Samples saved to: {voice_dir}")
    print("\nNext steps:")
    print("  1. Review your recordings")
    print("  2. Delete any poor quality samples")
    print("  3. Run train_voice.py to train your voice model")
    print("="*60)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nRecording cancelled by user.")
    except Exception as e:
        print(f"\nError: {e}")
