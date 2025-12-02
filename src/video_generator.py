"""
Video Generator Module
Complete pipeline for generating AI avatar videos
"""
import os
from pathlib import Path
from typing import Optional, Dict, Any
import subprocess

from .voice_cloner import VoiceCloner
from .face_animator import FaceAnimator
from .config import config


class VideoGenerator:
    """Complete video generation pipeline"""
    
    def __init__(
        self,
        voice_engine: str = None,
        face_engine: str = None
    ):
        """
        Initialize video generator
        
        Args:
            voice_engine: Voice cloning engine ('coqui' or 'elevenlabs')
            face_engine: Face animation engine ('wav2lip' or 'sadtalker')
        """
        self.voice_cloner = VoiceCloner(engine=voice_engine)
        self.face_animator = FaceAnimator(engine=face_engine)
        self.output_dir = Path(config.get('paths.output_videos'))
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def generate_video(
        self,
        text: str,
        face_image: str,
        output_name: str,
        speaker_audio: Optional[str] = None,
        voice_id: Optional[str] = None,
        background_video: Optional[str] = None,
        add_background_music: bool = False
    ) -> Dict[str, Any]:
        """
        Generate complete avatar video from text
        
        Args:
            text: Script text to speak
            face_image: Path to face image or video
            output_name: Output video filename (without extension)
            speaker_audio: Reference audio for voice cloning
            voice_id: Voice ID for commercial APIs
            background_video: Optional background video to composite
            add_background_music: Add background music
            
        Returns:
            Dictionary with output file paths and metadata
        """
        print("\n" + "="*50)
        print("Starting Video Generation Pipeline")
        print("="*50 + "\n")
        
        # Step 1: Generate audio from text
        print("Step 1: Generating voice audio...")
        audio_path = self.output_dir / f"{output_name}_audio.wav"
        
        try:
            self.voice_cloner.synthesize(
                text=text,
                output_path=str(audio_path),
                speaker_audio=speaker_audio,
                voice_id=voice_id
            )
        except Exception as e:
            print(f"Error generating audio: {e}")
            raise
        
        # Step 2: Animate face with audio
        print("\nStep 2: Animating face with audio...")
        video_path = self.output_dir / f"{output_name}_animated.mp4"
        
        try:
            self.face_animator.animate_face(
                face_image=face_image,
                audio_path=str(audio_path),
                output_path=str(video_path)
            )
        except Exception as e:
            print(f"Error animating face: {e}")
            raise
        
        # Step 3: Post-processing (optional)
        final_video = video_path
        
        if background_video:
            print("\nStep 3: Compositing with background...")
            final_video = self._add_background(video_path, background_video, output_name)
        
        if add_background_music:
            print("\nStep 4: Adding background music...")
            final_video = self._add_music(final_video, output_name)
        
        print("\n" + "="*50)
        print("Video Generation Complete!")
        print("="*50 + "\n")
        
        return {
            'video_path': str(final_video),
            'audio_path': str(audio_path),
            'text': text,
            'success': True
        }
    
    def _add_background(
        self,
        foreground_video: Path,
        background_video: str,
        output_name: str
    ) -> Path:
        """Composite foreground video onto background"""
        output_path = self.output_dir / f"{output_name}_with_bg.mp4"
        
        cmd = [
            "ffmpeg",
            "-i", str(background_video),
            "-i", str(foreground_video),
            "-filter_complex",
            "[1:v]scale=640:480[fg];[0:v][fg]overlay=W-w-10:10",
            "-c:a", "copy",
            str(output_path),
            "-y"
        ]
        
        try:
            subprocess.run(cmd, check=True, capture_output=True)
            print(f"Background composite saved: {output_path}")
            return output_path
        except subprocess.CalledProcessError as e:
            print(f"Warning: Could not add background: {e}")
            return foreground_video
    
    def _add_music(self, video_path: Path, output_name: str, music_volume: float = 0.1) -> Path:
        """Add background music to video"""
        # This is a placeholder - you would provide your own background music
        music_path = Path(config.get('paths.data')) / "background_music.mp3"
        
        if not music_path.exists():
            print("No background music file found, skipping...")
            return video_path
        
        output_path = self.output_dir / f"{output_name}_final.mp4"
        
        cmd = [
            "ffmpeg",
            "-i", str(video_path),
            "-i", str(music_path),
            "-filter_complex",
            f"[1:a]volume={music_volume}[music];[0:a][music]amix=inputs=2:duration=shortest",
            "-c:v", "copy",
            str(output_path),
            "-y"
        ]
        
        try:
            subprocess.run(cmd, check=True, capture_output=True)
            print(f"Music added: {output_path}")
            return output_path
        except subprocess.CalledProcessError as e:
            print(f"Warning: Could not add music: {e}")
            return video_path
    
    def batch_generate(
        self,
        scripts: list,
        face_image: str,
        output_prefix: str = "video",
        **kwargs
    ) -> list:
        """
        Generate multiple videos from a list of scripts
        
        Args:
            scripts: List of text scripts
            face_image: Face image/video to use
            output_prefix: Prefix for output filenames
            **kwargs: Additional arguments for generate_video
            
        Returns:
            List of output dictionaries
        """
        results = []
        
        for i, text in enumerate(scripts):
            print(f"\nGenerating video {i+1}/{len(scripts)}...")
            
            try:
                result = self.generate_video(
                    text=text,
                    face_image=face_image,
                    output_name=f"{output_prefix}_{i+1:03d}",
                    **kwargs
                )
                results.append(result)
            except Exception as e:
                print(f"Error generating video {i+1}: {e}")
                results.append({
                    'success': False,
                    'error': str(e),
                    'text': text
                })
        
        return results
