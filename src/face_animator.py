"""
Face Animation Module
Handles lip-sync and face animation using Wav2Lip or SadTalker
"""
import os
import cv2
import numpy as np
from pathlib import Path
from typing import Optional, Tuple
import subprocess

from .config import config


class FaceAnimator:
    """Face animation and lip-sync generation"""
    
    def __init__(self, engine: str = None):
        """
        Initialize face animator
        
        Args:
            engine: 'wav2lip' or 'sadtalker'
        """
        self.engine = engine or config.get('face.engine', 'wav2lip')
        self.quality = config.get('face.quality', 'high')
        self.fps = config.get('face.fps', 25)
        
        self.models_dir = Path(config.get('paths.models'))
        self._check_models()
    
    def _check_models(self):
        """Check if required models are downloaded"""
        if self.engine == 'wav2lip':
            model_path = self.models_dir / 'wav2lip_gan.pth'
            if not model_path.exists():
                print(f"Warning: Wav2Lip model not found at {model_path}")
                print("Download from: https://github.com/Rudrabha/Wav2Lip")
        elif self.engine == 'sadtalker':
            model_path = self.models_dir / 'sadtalker'
            if not model_path.exists():
                print(f"Warning: SadTalker models not found at {model_path}")
                print("Download from: https://github.com/OpenTalker/SadTalker")
    
    def animate_face(
        self,
        face_image: str,
        audio_path: str,
        output_path: str,
        face_video: Optional[str] = None
    ) -> str:
        """
        Animate face with audio (lip-sync)
        
        Args:
            face_image: Path to static face image or video
            audio_path: Path to audio file
            output_path: Output video path
            face_video: Optional: use video instead of static image
            
        Returns:
            Path to generated video
        """
        face_input = face_video if face_video else face_image
        
        if not Path(face_input).exists():
            raise FileNotFoundError(f"Face input not found: {face_input}")
        if not Path(audio_path).exists():
            raise FileNotFoundError(f"Audio not found: {audio_path}")
        
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        print(f"Animating face with {self.engine}...")
        
        if self.engine == 'wav2lip':
            return self._animate_wav2lip(face_input, audio_path, str(output_path))
        elif self.engine == 'sadtalker':
            return self._animate_sadtalker(face_input, audio_path, str(output_path))
        
        raise ValueError(f"Unknown engine: {self.engine}")
    
    def _animate_wav2lip(self, face_input: str, audio_path: str, output_path: str) -> str:
        """Animate using Wav2Lip"""
        wav2lip_dir = self.models_dir.parent / "Wav2Lip"
        
        if not wav2lip_dir.exists():
            print("Wav2Lip not installed. Please clone the repository:")
            print("git clone https://github.com/Rudrabha/Wav2Lip.git")
            raise FileNotFoundError(f"Wav2Lip directory not found: {wav2lip_dir}")
        
        checkpoint_path = self.models_dir / "wav2lip_gan.pth"
        
        # Build Wav2Lip command
        cmd = [
            "python",
            str(wav2lip_dir / "inference.py"),
            "--checkpoint_path", str(checkpoint_path),
            "--face", face_input,
            "--audio", audio_path,
            "--outfile", output_path,
            "--fps", str(self.fps),
        ]
        
        if self.quality == 'high':
            cmd.append("--nosmooth")
        
        print(f"Running: {' '.join(cmd)}")
        
        try:
            result = subprocess.run(cmd, check=True, capture_output=True, text=True)
            print("Wav2Lip animation complete!")
            return output_path
        except subprocess.CalledProcessError as e:
            print(f"Error: {e.stderr}")
            raise RuntimeError(f"Wav2Lip failed: {e}")
    
    def _animate_sadtalker(self, face_input: str, audio_path: str, output_path: str) -> str:
        """Animate using SadTalker"""
        sadtalker_dir = self.models_dir.parent / "SadTalker"
        
        if not sadtalker_dir.exists():
            print("SadTalker not installed. Please clone the repository:")
            print("git clone https://github.com/OpenTalker/SadTalker.git")
            raise FileNotFoundError(f"SadTalker directory not found: {sadtalker_dir}")
        
        # Build SadTalker command
        cmd = [
            "python",
            str(sadtalker_dir / "inference.py"),
            "--driven_audio", audio_path,
            "--source_image", face_input,
            "--result_dir", str(Path(output_path).parent),
            "--still",
            "--preprocess", "full",
        ]
        
        print(f"Running: {' '.join(cmd)}")
        
        try:
            result = subprocess.run(cmd, check=True, capture_output=True, text=True)
            print("SadTalker animation complete!")
            return output_path
        except subprocess.CalledProcessError as e:
            print(f"Error: {e.stderr}")
            raise RuntimeError(f"SadTalker failed: {e}")
    
    def extract_face(self, video_path: str, output_dir: str, max_frames: int = 100) -> list:
        """
        Extract face frames from video for training
        
        Args:
            video_path: Input video path
            output_dir: Directory to save face images
            max_frames: Maximum number of frames to extract
            
        Returns:
            List of extracted face image paths
        """
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        cap = cv2.VideoCapture(video_path)
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        
        frame_count = 0
        saved_count = 0
        saved_paths = []
        
        print(f"Extracting faces from: {video_path}")
        
        while cap.isOpened() and saved_count < max_frames:
            ret, frame = cap.read()
            if not ret:
                break
            
            # Extract every 10th frame
            if frame_count % 10 == 0:
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                faces = face_cascade.detectMultiScale(gray, 1.3, 5)
                
                for (x, y, w, h) in faces:
                    # Add padding
                    padding = int(w * 0.2)
                    x1 = max(0, x - padding)
                    y1 = max(0, y - padding)
                    x2 = min(frame.shape[1], x + w + padding)
                    y2 = min(frame.shape[0], y + h + padding)
                    
                    face_img = frame[y1:y2, x1:x2]
                    
                    output_path = output_dir / f"face_{saved_count:04d}.jpg"
                    cv2.imwrite(str(output_path), face_img)
                    saved_paths.append(str(output_path))
                    saved_count += 1
                    break  # Only save first face per frame
            
            frame_count += 1
        
        cap.release()
        print(f"Extracted {saved_count} face images to: {output_dir}")
        
        return saved_paths
