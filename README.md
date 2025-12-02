# Video Avatar System for Job Interviews

An open-source Python system for creating AI-powered video avatars that clone your voice and animate your face. Perfect for job applications, video interviews, and professional presentations.

## 🎯 Features

### Core Capabilities
- **Voice Cloning**: Clone your voice using Coqui TTS (open-source) with upgrade path to ElevenLabs
- **Face Animation**: Animate your face with lip-sync using Wav2Lip or SadTalker
- **Video Generation**: Create professional videos from text scripts
- **GPU Accelerated**: CUDA support for faster processing
- **Commercial API Ready**: Easy integration with ElevenLabs and D-ID

### Web Interface (NEW!)
- **📤 Upload Tab**: Upload photos, videos, and voice recordings
- **📸 Headshot Studio**: Professional webcam-based headshot capture
  - Live camera preview with positioning guides
  - Face detection with Rule of thirds overlay
  - Auto-enhance (brightness, contrast, sharpness)
  - Auto-crop to face
  - Gallery view with download/delete
- **🎙️ Voice Clone**: Train custom voices that sound exactly like you
  - Browser-based audio recording
  - Upload audio samples (WAV/MP3)
  - Train voice models (minimum 10s, recommended 30-60s)
  - Voice library management with quality scores
  - **10 Emotion presets**: Neutral, Happy, Excited, Sad, Serious, Empathetic, Angry, Calm, Confident, Whisper
  - Real-time emotion testing with live preview
  - Seamless integration with avatar generation
- **🎥 Record Tab**: Browser-based video and audio recording
  - Camera preview before recording
  - Virtual backgrounds (Original, Blur, Office)
  - In-browser playback of recordings
  - Teleprompter overlay with speed control
  - Combined video + audio recording
- **✨ Enhance Images Tab**: AI-powered image enhancement
  - Quality enhancement (brightness, contrast, sharpness, color)
  - Resolution upscaling (2x, 4x, 8x)
  - Background removal and replacement
  - Face detection and cropping
  - Style transfer (professional, artistic, sketch, painting)
  - Batch processing support
- **📁 Manage Recordings Tab**: Complete file management
  - View all server recordings
  - Play videos in modal player
  - Download recordings
  - Rename files for organization
  - Delete unwanted recordings
- **📝 Practice Script**: Professional 5-minute interview script with mannerisms guide
- **🚀 Generate Avatar Video**: Advanced custom script editor (HeyGen-inspired)
  - Type or paste any custom script
  - Real-time statistics (character count, word count, duration)
  - **Custom voice selection**: Use your trained voices
  - **🎭 Emotion/Tone control**: Apply emotions to any voice
  - Multi-language support (8 languages)
  - Voice engine selection (Google TTS, Coqui, ElevenLabs, Custom)
  - Speech speed control (0.75x - 1.5x)
  - Lip-sync model choice (Wav2Lip or SadTalker)
  - Optional background music with volume control
  - Live generation preview
  - Visual progress tracking (4 stages)
  - **Accurate lip-sync** - Avatar speaks your script naturally with YOUR voice

### Recording Tools
- Voice recording with quality settings
- Video recording with camera controls
- Professional script for capturing movements and mannerisms
- Desktop GUI alternative (optional)

### Configuration
- YAML-based configuration with environment variables
- Flexible output paths and quality settings
- Easy API key management

## 📋 Requirements

- Python 3.8+
- CUDA-capable GPU (recommended, but CPU works too)
- FFmpeg
- 4GB+ RAM (8GB+ recommended)
- Microphone (for voice recording)
- Webcam (for reference video recording)

## 🚀 Quick Start

### 1. Installation

```bash
# Clone or navigate to the project
cd video-avatar-system

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install FFmpeg (if not already installed)
# Ubuntu/Debian: sudo apt-get install ffmpeg
# macOS: brew install ffmpeg
# Windows: Download from https://ffmpeg.org/download.html

# Copy environment configuration
cp .env.example .env
# Edit .env with your settings
```

### 2. Install Face Animation Models

#### Option A: SadTalker (Recommended)

```bash
# Clone SadTalker repository
cd models
git clone https://github.com/OpenTalker/SadTalker.git
cd SadTalker

# Download checkpoints
bash scripts/download_models.sh

cd ../..
```

#### Option B: Wav2Lip

```bash
# Clone Wav2Lip repository
cd models
git clone https://github.com/Rudrabha/Wav2Lip.git
cd Wav2Lip

# Download pretrained model
wget 'https://iiitaphyd-my.sharepoint.com/:u:/g/personal/radrabha_m_research_iiit_ac_in/Eb3LEzbfuKlJiR600lQWRxgBIY27JZg80f7V9jtMfbNDaQ?download=1' -O checkpoints/wav2lip_gan.pth

cd ../..
```

### 3. Record Your Training Data

```bash
# Record voice samples (5-10 minutes recommended)
python scripts/record_voice.py --duration 600 --output data/voice_samples/my_voice.wav

# Record reference video (or use existing photos)
python scripts/record_video.py --duration 30 --output data/reference_videos/my_face.mp4
```

### 4. Train Your Voice Model (Optional)

```bash
# Fine-tune on your voice samples
python scripts/train_voice.py --input data/voice_samples/my_voice.wav --output models/my_voice_model
```

### 5. Generate Your First Video

```bash
# Create a script file
echo "Hello, my name is John and I'm excited about this opportunity. I have 5 years of experience in software development." > examples/interview_intro.txt

# Generate video using SadTalker
python scripts/generate_video.py \
    --script examples/interview_intro.txt \
    --reference-image data/face_images/portrait.jpg \
    --output output/interview_video.mp4 \
    --method sadtalker

# Or using Wav2Lip
python scripts/generate_video.py \
    --script examples/interview_intro.txt \
    --reference-video data/reference_videos/my_face.mp4 \
    --output output/interview_video.mp4 \
    --method wav2lip
```

## 📖 Usage Guide

### Recording Voice Samples

For best voice cloning results:
- Record in a quiet environment
- Speak naturally and clearly
- Include varied sentences and emotions
- Minimum 5 minutes, recommended 10-30 minutes

```bash
python scripts/record_voice.py --duration 600 --output data/voice_samples/my_voice.wav
```

### Recording Reference Video/Photos

For face animation:
- Good lighting (front-facing, no harsh shadows)
- Neutral expression or slight smile
- Look directly at camera
- High resolution (720p or higher)

```bash
# Record video
python scripts/record_video.py --duration 30 --output data/reference_videos/reference.mp4

# Or use a photo (for SadTalker)
# Just place your portrait photo in data/face_images/
```

### Creating Videos

1. **Write your script** (text file with your speech)
2. **Choose animation method**:
   - **SadTalker**: Better quality, uses static image, more expressive
   - **Wav2Lip**: Uses video, better lip-sync
3. **Generate video**:

```bash
python scripts/generate_video.py \
    --script my_script.txt \
    --reference-image my_photo.jpg \
    --output output.mp4 \
    --method sadtalker
```

## 🔧 Configuration

Edit `config.yaml` to customize:

- Video resolution and quality
- Voice model settings
- Animation method and parameters
- GPU settings
- Post-processing effects

Edit `.env` for:

- API keys (for commercial services)
- Directory paths
- Quick settings

## 📁 Project Structure

```
video-avatar-system/
├── src/                      # Core modules
│   ├── voice_cloner.py       # Voice cloning logic
│   ├── face_animator.py      # Face animation logic
│   ├── video_generator.py    # Video generation
│   └── config.py             # Configuration loader
├── scripts/                  # Utility scripts
│   ├── record_voice.py       # Record voice samples
│   ├── record_video.py       # Record reference videos
│   ├── train_voice.py        # Train voice model
│   └── generate_video.py     # Main generation script
├── data/                     # Training data
│   ├── voice_samples/        # Voice recordings
│   ├── face_images/          # Reference photos
│   └── reference_videos/     # Reference videos
├── models/                   # Trained models
│   ├── Wav2Lip/              # Wav2Lip model
│   └── SadTalker/            # SadTalker model
├── output/                   # Generated videos
├── config.yaml               # Main configuration
├── .env.example              # Environment template
└── requirements.txt          # Python dependencies
```

## 🚀 Advanced Usage

### Using Commercial APIs

For higher quality, you can integrate commercial services:

#### ElevenLabs Voice API

```bash
# Install ElevenLabs SDK
pip install elevenlabs

# Add to .env
ELEVENLABS_API_KEY=your_key_here
```

Enable in `config.yaml`:
```yaml
commercial_apis:
  elevenlabs:
    enabled: true
    api_key: "${ELEVENLABS_API_KEY}"
```

#### D-ID Video API

```bash
# Add to .env
DID_API_KEY=your_key_here

# Enable in config.yaml
commercial_apis:
  did:
    enabled: true
    api_key: "${DID_API_KEY}"
```

### Custom Training

Fine-tune voice model on your data:

```bash
python scripts/train_voice.py \
    --input data/voice_samples/ \
    --output models/my_custom_voice \
    --epochs 1000 \
    --batch-size 32
```

## 🎬 Tips for Job Interviews

1. **Script Preparation**:
   - Write naturally as you would speak
   - Include pauses (use "..." or multiple periods)
   - Practice reading it aloud first

2. **Best Video Practices**:
   - Dress professionally in your reference photo/video
   - Use professional background
   - Good lighting (natural light or ring light)
   - Look at camera (eye contact)

3. **Technical Quality**:
   - Use 1080p resolution for professional look
   - Render at high quality (CRF 18-20)
   - Test audio levels
   - Check lip-sync quality

4. **Content Ideas**:
   - Introduction videos
   - Answering common interview questions
   - Portfolio/project explanations
   - Thank you messages

## 🐛 Troubleshooting

### Common Issues

**CUDA Out of Memory**:
```yaml
# Reduce batch size in config.yaml
performance:
  batch_size: 4
  fp16: true
```

**Poor Lip Sync**:
- Try different animation method
- Use higher quality reference video
- Ensure audio is clear

**Voice Doesn't Sound Like Me**:
- Record more voice samples (20-30 minutes)
- Speak more naturally during recording
- Try fine-tuning with train_voice.py

**Slow Processing**:
- Enable GPU in config.yaml
- Reduce video resolution
- Use fp16 mode

## 📚 Resources

- [Coqui TTS Documentation](https://tts.readthedocs.io/)
- [Wav2Lip Paper](https://arxiv.org/abs/2008.10010)
- [SadTalker GitHub](https://github.com/OpenTalker/SadTalker)
- [ElevenLabs API](https://elevenlabs.io/docs)
- [D-ID API](https://docs.d-id.com/)

## 📄 License

MIT License - Feel free to use for personal and commercial projects.

## 🤝 Contributing

Contributions welcome! Please feel free to submit pull requests.

## ⚠️ Ethical Use

This tool is designed for legitimate purposes like job applications and presentations. Please:
- Only use your own voice and likeness
- Disclose AI-generated content when appropriate
- Respect privacy and consent
- Follow platform terms of service
- Don't use for deception or fraud

## 🆘 Support

For issues or questions:
1. Check the troubleshooting section
2. Review configuration files
3. Check logs in `logs/video_avatar.log`
4. Open an issue on GitHub

---

**Happy Video Creating! 🎥✨**
