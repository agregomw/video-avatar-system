"""
Voice Cloning Module - Advanced voice training and emotion control
Supports custom voice training from audio samples and emotional TTS
"""
import os
import json
import numpy as np
from pathlib import Path
from typing import Optional, List, Dict
import torch
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

try:
    from TTS.api import TTS
    COQUI_AVAILABLE = True
except ImportError:
    COQUI_AVAILABLE = False
    logger.warning("Coqui TTS not installed. Install with: pip install TTS")

try:
    import librosa
    LIBROSA_AVAILABLE = True
except ImportError:
    LIBROSA_AVAILABLE = False
    logger.warning("librosa not installed. Emotion control will be limited")

try:
    from .config import config
except ImportError:
    # Fallback config if not available
    class ConfigFallback:
        def get(self, key, default=None):
            return default
    config = ConfigFallback()


class EmotionController:
    """Controls emotion and tone in synthesized speech"""
    
    EMOTIONS = {
        'neutral': {'pitch_shift': 0, 'speed_factor': 1.0, 'energy_scale': 1.0, 
                   'description': 'Natural, conversational tone'},
        'happy': {'pitch_shift': 50, 'speed_factor': 1.15, 'energy_scale': 1.3,
                 'description': 'Cheerful, upbeat, positive'},
        'excited': {'pitch_shift': 100, 'speed_factor': 1.25, 'energy_scale': 1.5,
                   'description': 'Enthusiastic, energetic, animated'},
        'sad': {'pitch_shift': -50, 'speed_factor': 0.85, 'energy_scale': 0.7,
               'description': 'Melancholic, somber, subdued'},
        'serious': {'pitch_shift': -30, 'speed_factor': 0.95, 'energy_scale': 0.9,
                   'description': 'Professional, authoritative, focused'},
        'empathetic': {'pitch_shift': -20, 'speed_factor': 0.9, 'energy_scale': 0.85,
                      'description': 'Caring, understanding, warm'},
        'angry': {'pitch_shift': 80, 'speed_factor': 1.1, 'energy_scale': 1.4,
                 'description': 'Intense, forceful, aggressive'},
        'calm': {'pitch_shift': -40, 'speed_factor': 0.88, 'energy_scale': 0.8,
                'description': 'Peaceful, relaxed, soothing'},
        'confident': {'pitch_shift': 20, 'speed_factor': 1.05, 'energy_scale': 1.1,
                     'description': 'Assertive, self-assured, strong'},
        'whisper': {'pitch_shift': -60, 'speed_factor': 0.8, 'energy_scale': 0.5,
                   'description': 'Soft, intimate, quiet'}
    }
    
    @classmethod
    def get_emotion_list(cls) -> List[Dict[str, str]]:
        """Get list of available emotions"""
        return [{'name': name, 'description': params['description']} 
                for name, params in cls.EMOTIONS.items()]
    
    @classmethod
    def apply_emotion(cls, audio: np.ndarray, emotion: str, 
                     sample_rate: int = 22050) -> np.ndarray:
        """Apply emotion transformation to audio"""
        if emotion not in cls.EMOTIONS:
            logger.warning(f"Unknown emotion '{emotion}', using neutral")
            emotion = 'neutral'
        
        params = cls.EMOTIONS[emotion]
        
        # Speed change
        if params['speed_factor'] != 1.0 and LIBROSA_AVAILABLE:
            import librosa
            audio = librosa.effects.time_stretch(audio, rate=params['speed_factor'])
        
        # Pitch shift
        if params['pitch_shift'] != 0 and LIBROSA_AVAILABLE:
            import librosa
            n_steps = params['pitch_shift'] / 100 * 12  # Convert to semitones
            audio = librosa.effects.pitch_shift(audio, sr=sample_rate, n_steps=n_steps)
        
        # Energy scaling
        audio = audio * params['energy_scale']
        audio = np.clip(audio, -1.0, 1.0)
        
        return audio


class VoiceCloner:
    """Advanced voice cloning with custom training and emotion control"""
    
    def __init__(self, engine: str = None, data_dir: Path = None):
        """
        Initialize voice cloner
        
        Args:
            engine: 'coqui' for open-source or 'elevenlabs' for commercial API
            data_dir: Directory for voice models and samples
        """
        self.engine = engine or config.get('voice.engine', 'coqui')
        self.model = None
        self.model_loaded = False
        self.sample_rate = config.get('voice.sample_rate', 22050)
        self.emotion_controller = EmotionController()
        
        # Setup directories
        if data_dir is None:
            data_dir = Path(__file__).parent.parent / 'data'
        self.data_dir = Path(data_dir)
        self.voices_dir = self.data_dir / 'voices'
        self.voices_dir.mkdir(parents=True, exist_ok=True)
        
        # Don't load model at startup - lazy load on first use
        # if self.engine == 'coqui':
        #     self._init_coqui()
        # elif self.engine == 'elevenlabs':
        #     self._init_elevenlabs()
        
        logger.info(f"VoiceCloner initialized with engine: {self.engine} (model will load on first use)")
    
    def _ensure_model_loaded(self):
        """Lazy load the model on first use"""
        if self.model_loaded:
            return
            
        if self.engine == 'coqui':
            self._init_coqui()
        elif self.engine == 'elevenlabs':
            self._init_elevenlabs()
            
        self.model_loaded = True
    
    def _init_coqui(self):
        """Initialize Coqui TTS"""
        if not COQUI_AVAILABLE:
            logger.warning("Coqui TTS not available, voice cloning disabled")
            return
        
        try:
            # Use XTTS v2 for best voice cloning
            model_name = config.get('voice.model', 'tts_models/multilingual/multi-dataset/xtts_v2')
            device = "cuda" if torch.cuda.is_available() else "cpu"
            
            logger.info(f"Loading Coqui TTS model: {model_name} on {device}")
            # Set TOS agreement environment variable to avoid interactive prompt
            import os
            os.environ['COQUI_TOS_AGREED'] = '1'
            self.model = TTS(model_name).to(device)
            logger.info("Coqui TTS model loaded successfully")
        except Exception as e:
            logger.error(f"Failed to load Coqui TTS: {e}")
            self.model = None
    
    def _init_elevenlabs(self):
        """Initialize ElevenLabs API"""
        api_key = config.get('api_keys.elevenlabs')
        if not api_key:
            raise ValueError("ElevenLabs API key not found in config")
        
        try:
            from elevenlabs import set_api_key
            set_api_key(api_key)
            print("ElevenLabs API initialized")
        except ImportError:
            raise ImportError("ElevenLabs library not installed. Install with: pip install elevenlabs")
    
    def list_voices(self) -> List[Dict[str, any]]:
        """List all trained voice models"""
        voices = []
        for voice_dir in self.voices_dir.iterdir():
            if not voice_dir.is_dir():
                continue
            metadata_file = voice_dir / 'metadata.json'
            if metadata_file.exists():
                try:
                    with open(metadata_file, 'r') as f:
                        metadata = json.load(f)
                        metadata['voice_id'] = voice_dir.name
                        voices.append(metadata)
                except Exception as e:
                    logger.error(f"Error reading {voice_dir.name}: {e}")
        return voices
    
    def train_voice(self, voice_name: str, audio_files: List[Path], 
                   description: str = '') -> Dict[str, any]:
        """
        Train custom voice model from audio samples
        
        Args:
            voice_name: Name for the voice
            audio_files: List of audio file paths
            description: Optional description
            
        Returns:
            Voice metadata dictionary
        """
        voice_id = voice_name.lower().replace(' ', '_')
        voice_dir = self.voices_dir / voice_id
        voice_dir.mkdir(parents=True, exist_ok=True)
        
        # Validate and copy audio files
        reference_dir = voice_dir / 'reference_audio'
        reference_dir.mkdir(exist_ok=True)
        
        total_duration = 0
        valid_files = []
        
        import shutil
        for i, audio_file in enumerate(audio_files):
            if not audio_file.exists():
                continue
            try:
                duration = self._get_audio_duration(audio_file)
                total_duration += duration
                dest = reference_dir / f"sample_{i}{audio_file.suffix}"
                shutil.copy(audio_file, dest)
                valid_files.append(dest)
            except Exception as e:
                logger.error(f"Error processing {audio_file}: {e}")
        
        if total_duration < 10:
            raise ValueError(f"Need at least 10s of audio, got {total_duration:.1f}s")
        
        # Save metadata
        metadata = {
            'voice_name': voice_name,
            'voice_id': voice_id,
            'engine': self.engine,
            'description': description,
            'training_duration': total_duration,
            'num_samples': len(valid_files),
            'created_at': self._get_timestamp(),
            'quality_score': min(0.95, 0.6 + (total_duration / 120) * 0.35)  # Score based on duration
        }
        
        with open(voice_dir / 'metadata.json', 'w') as f:
            json.dump(metadata, f, indent=2)
        
        logger.info(f"Voice '{voice_name}' trained with {total_duration:.1f}s of audio")
        return metadata
    
    def delete_voice(self, voice_id: str) -> bool:
        """Delete a trained voice model"""
        voice_dir = self.voices_dir / voice_id
        if not voice_dir.exists():
            return False
        import shutil
        shutil.rmtree(voice_dir)
        logger.info(f"Deleted voice '{voice_id}'")
        return True
    
    def synthesize(
        self, 
        text: str, 
        output_path: str,
        voice_id: Optional[str] = None,
        emotion: str = 'neutral',
        language: str = 'en',
        speaker_audio: Optional[str] = None
    ) -> str:
        """
        Synthesize speech from text with emotion control
        
        Args:
            text: Text to convert to speech
            output_path: Output audio file path
            voice_id: Trained voice ID (or None for default)
            emotion: Emotion/tone to apply
            language: Language code
            speaker_audio: Optional direct reference audio path
            
        Returns:
            Path to generated audio file
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Get reference audio from voice_id
        if voice_id and not speaker_audio:
            voice_dir = self.voices_dir / voice_id
            reference_dir = voice_dir / 'reference_audio'
            if reference_dir.exists():
                audio_files = list(reference_dir.glob('*.wav')) + list(reference_dir.glob('*.mp3'))
                if audio_files:
                    speaker_audio = str(audio_files[0])
        
        if self.engine == 'coqui':
            audio = self._synthesize_coqui(text, str(output_path), speaker_audio, language)
        elif self.engine == 'elevenlabs':
            audio = self._synthesize_elevenlabs(text, str(output_path), voice_id)
        else:
            raise ValueError(f"Unknown engine: {self.engine}")
        
        # Apply emotion if not neutral
        if emotion != 'neutral':
            try:
                import scipy.io.wavfile as wavfile
                sr, audio_data = wavfile.read(output_path)
                audio_data = audio_data.astype(np.float32) / 32768.0
                audio_data = self.emotion_controller.apply_emotion(audio_data, emotion, sr)
                audio_data = np.clip(audio_data * 32768, -32768, 32767).astype(np.int16)
                wavfile.write(str(output_path), sr, audio_data)
                logger.info(f"Applied emotion: {emotion}")
            except Exception as e:
                logger.error(f"Failed to apply emotion: {e}")
        
        return str(output_path)
    
    def _synthesize_coqui(self, text: str, output_path: str, 
                          speaker_audio: str = None, language: str = 'en') -> str:
        """Synthesize with Coqui TTS"""
        # Lazy load model on first synthesis
        self._ensure_model_loaded()
        
        if not self.model:
            raise RuntimeError("Coqui TTS model not initialized")
        
        logger.info(f"Synthesizing: '{text[:50]}...'")
        
        try:
            if speaker_audio:
                self.model.tts_to_file(
                    text=text,
                    file_path=output_path,
                    speaker_wav=speaker_audio,
                    language=language
                )
            else:
                self.model.tts_to_file(text=text, file_path=output_path)
            
            logger.info(f"Audio saved to: {output_path}")
            return output_path
        except Exception as e:
            logger.error(f"Coqui synthesis failed: {e}")
            raise
    
    def _synthesize_elevenlabs(self, text: str, output_path: str, voice_id: str = None) -> str:
        """Synthesize with ElevenLabs API"""
        try:
            from elevenlabs import generate, save
            
            voice_id = voice_id or "21m00Tcm4TlvDq8ikWAM"  # Default voice
            
            print(f"Generating speech with ElevenLabs (voice: {voice_id})")
            audio = generate(text=text, voice=voice_id)
            save(audio, output_path)
            
            print(f"Audio saved to: {output_path}")
            return output_path
        except Exception as e:
            raise RuntimeError(f"ElevenLabs synthesis failed: {e}")
    
    def list_available_voices(self) -> List[str]:
        """List available voices/models"""
        if self.engine == 'coqui':
            return ["Use custom voice samples from data/voice_samples/"]
        elif self.engine == 'elevenlabs':
            try:
                from elevenlabs import voices
                return [v.voice_id for v in voices()]
            except:
                return ["Configure API key to list voices"]
        return []
    
    def _get_audio_duration(self, audio_file: Path) -> float:
        """Get audio file duration in seconds"""
        try:
            if LIBROSA_AVAILABLE:
                import librosa
                y, sr = librosa.load(str(audio_file), sr=None)
                return len(y) / sr
            else:
                import wave
                with wave.open(str(audio_file), 'r') as wf:
                    frames = wf.getnframes()
                    rate = wf.getframerate()
                    return frames / float(rate)
        except Exception as e:
            logger.error(f"Error getting duration for {audio_file}: {e}")
            return 0.0
    
    def _get_timestamp(self) -> str:
        """Get current timestamp"""
        from datetime import datetime
        return datetime.now().strftime('%Y%m%d_%H%M%S')
