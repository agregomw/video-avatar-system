"""
AI Video Avatar Generator
Generate professional video avatars with voice cloning and face animation
for job interviews and video applications.
"""

__version__ = "0.1.0"
__author__ = "Your Name"

# Import modules conditionally based on dependencies
try:
    from .voice_cloner import VoiceCloner
    from .face_animator import FaceAnimator
    from .video_generator import VideoGenerator
    __all__ = ["VoiceCloner", "FaceAnimator", "VideoGenerator", "ImageEnhancer"]
except ImportError as e:
    print(f"Warning: Some modules not available ({e})")
    __all__ = ["ImageEnhancer"]

# ImageEnhancer has minimal dependencies (Pillow, OpenCV)
try:
    from .image_enhancer import ImageEnhancer
except ImportError:
    print("Warning: ImageEnhancer not available")
