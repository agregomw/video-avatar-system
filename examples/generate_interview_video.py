"""
Example: Generate a simple job interview introduction video
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from voice_cloner import VoiceCloner
from face_animator import FaceAnimator
from video_generator import VideoGenerator
from config import load_config


def main():
    # Load configuration
    config = load_config()
    
    # Interview introduction script
    script = """
    Hello, my name is Alex Johnson, and I'm thrilled to be applying for the Senior Software Engineer position at your company.
    
    I have over 5 years of experience in full-stack development, with a strong focus on Python, JavaScript, and cloud technologies.
    
    In my current role, I've led a team of developers in building scalable microservices that handle millions of requests per day.
    
    I'm particularly excited about your company's mission to innovate in the AI space, as I've been working with machine learning models for the past two years.
    
    I believe my experience in building robust, production-ready systems combined with my passion for emerging technologies makes me a great fit for this role.
    
    I look forward to discussing how I can contribute to your team. Thank you for considering my application.
    """
    
    print("Generating job interview video...")
    print("=" * 60)
    
    # Initialize components
    voice_cloner = VoiceCloner(config)
    face_animator = FaceAnimator(config)
    video_generator = VideoGenerator(config)
    
    # Step 1: Generate speech
    print("\n📢 Step 1: Generating speech...")
    audio_path = voice_cloner.generate_speech(script)
    print(f"✅ Audio generated: {audio_path}")
    
    # Step 2: Animate face
    print("\n🎭 Step 2: Animating face...")
    reference_image = Path(config['paths']['face_images_dir']) / 'portrait.jpg'
    
    if not reference_image.exists():
        print("⚠️  Warning: No reference image found. Please add a portrait photo to:")
        print(f"   {reference_image}")
        print("\n   For this example, we'll skip animation.")
        return
    
    animated_video = face_animator.animate_with_sadtalker(
        str(reference_image),
        audio_path
    )
    print(f"✅ Animation complete: {animated_video}")
    
    # Step 3: Finalize video
    print("\n🎬 Step 3: Finalizing video...")
    output_path = Path(config['paths']['output_dir']) / 'interview_intro.mp4'
    final_video = video_generator.finalize_video(
        animated_video,
        audio_path,
        str(output_path)
    )
    
    print("\n" + "=" * 60)
    print("✨ Video generation complete!")
    print(f"📹 Output: {final_video}")
    print("\n💡 Tip: Review the video and adjust settings in config.yaml if needed.")


if __name__ == '__main__':
    main()
