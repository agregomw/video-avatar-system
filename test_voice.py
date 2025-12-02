#!/usr/bin/env python3
"""
Simple voice generation test using gTTS
"""

from gtts import gTTS
import os
from pathlib import Path

print("🎙️  Testing Voice Generation")
print("=" * 60)

# Create output directory if it doesn't exist
output_dir = Path("output")
output_dir.mkdir(exist_ok=True)

# Test script
test_text = """
Hello, my name is Alex, and I'm excited to apply for this position.
I have 5 years of experience in software development.
Thank you for considering my application!
"""

print("\n📝 Script text:")
print(test_text)

print("\n🔊 Generating speech...")
try:
    # Generate speech
    tts = gTTS(text=test_text, lang='en', slow=False)
    
    # Save to file
    output_file = output_dir / "test_voice.mp3"
    tts.save(str(output_file))
    
    print(f"✅ Speech generated successfully!")
    print(f"📁 Output file: {output_file}")
    print(f"📊 File size: {output_file.stat().st_size / 1024:.2f} KB")
    
    print("\n✨ Voice generation test passed!")
    print("\n💡 You can play this file with:")
    print(f"   - Windows: start {output_file}")
    print(f"   - Linux: mpv {output_file} or vlc {output_file}")
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
