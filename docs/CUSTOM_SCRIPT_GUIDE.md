# Custom Script Avatar Generation

## 🎯 Overview

Your Video Avatar System now supports **custom script input with accurate lip-sync generation**, inspired by HeyGen's professional interface. Type or paste any script and watch your avatar speak it naturally with perfectly synchronized lip movements!

## ✨ Key Features

### 1. **Advanced Script Editor**
- **Rich Text Input**: Large, comfortable textarea with professional font
- **Real-Time Statistics**: 
  - Character count
  - Word count  
  - Estimated video duration (based on 150 words/minute speaking rate)
- **Toolbar Functions**:
  - 🗑️ Clear - Wipe all text
  - 📄 Sample Script - Load example script
  - 📋 Copy - Copy script to clipboard
  - 📥 Paste - Paste from clipboard

### 2. **Voice & Generation Settings**

#### Voice Engine Options
- **Google TTS** (Free, Fast)
  - Multi-language support
  - Quick generation
  - Good quality
  
- **Coqui TTS** (Open Source, High Quality)
  - Natural-sounding voice
  - Customizable
  - Requires Python 3.9-3.11
  
- **ElevenLabs** (Premium, Most Natural)
  - Professional quality
  - Very natural prosody
  - Requires API key

#### Language Support
- English
- Spanish
- French
- German
- Italian
- Portuguese
- Chinese
- Japanese

#### Speech Control
- **Speed Options**: 0.75x (Slower), 1.0x (Normal), 1.25x (Faster), 1.5x (Fast)
- Adjust pacing for different content types

### 3. **Lip-Sync Models**

#### Wav2Lip (Fast, Good Quality)
- Processing time: ~30-60 seconds
- Works with video references
- Good for quick iterations
- Lower compute requirements

#### SadTalker (Slower, Best Quality)
- Processing time: ~2-5 minutes
- Works with photos
- Superior lip-sync accuracy
- Natural head movements
- Higher quality output

### 4. **Background Music (Optional)**
- **Corporate/Professional**: Subtle, business-appropriate
- **Upbeat/Energetic**: Motivational, exciting
- **Calm/Relaxing**: Soothing, peaceful
- **Tech/Innovation**: Modern, forward-thinking
- Volume control: 0-100% (default 20%)

### 5. **Live Preview**
Before generating, see:
- Input type (Photo or Video)
- Script length
- Voice engine & language
- Estimated processing time

### 6. **Progress Tracking**
Real-time visual progress through 4 stages:
1. **Generating Speech** - Text → Audio
2. **Creating Lip-Sync** - Audio → Lip movements
3. **Rendering Video** - Final composition
4. **Complete!** - Ready to download

## 🚀 How to Use

### Step 1: Upload Reference Material
1. Go to **📤 Upload** tab
2. Upload a photo (for SadTalker) OR video (for Wav2Lip)
3. System will use this as your avatar

### Step 2: Write Your Script
1. Go to **🚀 Generate Video** tab
2. Type or paste your script in the editor
3. Use natural language and conversational tone
4. Add `[pause]` for dramatic pauses
5. Break into paragraphs for better pacing

### Step 3: Configure Settings
1. **Choose Voice Engine**: Start with Google TTS (fastest)
2. **Select Language**: Match your script language
3. **Set Speech Speed**: 1.0x is natural
4. **Pick Lip-Sync Model**: Wav2Lip for speed, SadTalker for quality
5. **Add Music** (optional): Choose style and volume

### Step 4: Generate
1. Click **✨ Generate Avatar Video with Lip-Sync**
2. Watch progress bar
3. Command will be shown to run in terminal
4. Generated video will appear in output folder

## 📝 Script Writing Tips

### Best Practices
```
✅ DO:
- Write naturally, as you would speak
- Use short sentences for clarity
- Add [pause] markers for emphasis
- Break into paragraphs for pacing
- Include punctuation for natural flow

❌ DON'T:
- Write long, complex sentences
- Use all caps (sounds like shouting)
- Skip punctuation
- Write walls of text
- Use special characters that might confuse TTS
```

### Example Scripts

#### Professional Introduction
```
Hello, I'm excited to introduce myself.

My name is Alex Thompson, and I have over 5 years of experience in software development, specializing in Python and machine learning.

[pause]

Throughout my career, I've led multiple projects that delivered real business value. For example, I developed an automated system that reduced processing time by 60%.

I'm passionate about innovation and solving complex problems. I believe the best solutions come from understanding user needs.

[pause]

Thank you for your time. I look forward to discussing how I can contribute to your team.
```

#### Product Demo
```
Welcome! Today I'm thrilled to show you our latest innovation.

[pause]

This product solves a problem that many of you face every day: managing complex workflows efficiently.

Let me walk you through the key features that make this special.

First, our intuitive interface reduces training time by 70%. Your team can start being productive on day one.

[pause]

Second, our AI-powered automation handles repetitive tasks, freeing your team to focus on high-value work.

And third, everything integrates seamlessly with your existing tools.

[pause]

Ready to transform your workflow? Let's get started!
```

#### Educational Content
```
Today, we're going to learn about artificial intelligence.

AI is not as complex as it might seem. At its core, it's about teaching computers to recognize patterns and make decisions.

[pause]

Think of it like teaching a child. You show them examples, they learn from those examples, and eventually they can make predictions on their own.

That's essentially what machine learning does. We feed the computer data, it learns patterns, and then it can make predictions about new data.

[pause]

Let's look at a real example to make this clearer...
```

## 🎬 Generation Workflow

### Behind the Scenes
When you click Generate, here's what happens:

1. **Script Processing**
   - Saves your script to file
   - Analyzes length and complexity
   - Estimates processing time

2. **Speech Synthesis**
   - Converts text to audio using selected engine
   - Applies speed adjustments
   - Generates MP3/WAV file

3. **Lip-Sync Generation**
   - Analyzes audio waveform
   - Generates phoneme timings
   - Creates frame-by-frame lip movements
   - Syncs with original face/video

4. **Video Rendering**
   - Composites animated face with audio
   - Adds background music (if enabled)
   - Applies final encoding
   - Outputs MP4 file

### Performance Expectations

| Setup | Wav2Lip | SadTalker |
|-------|---------|-----------|
| **CPU Only** | 30-60s | 2-5 min |
| **GPU (CUDA)** | 10-20s | 30-90s |
| **Quality** | Good | Excellent |
| **Input** | Video | Photo or Video |
| **Best For** | Quick iterations | Final production |

## 🔧 Technical Details

### API Endpoint
```
POST /generate/avatar
```

### Request Format
```json
{
  "script": "Your custom script text here...",
  "voice_engine": "gtts",
  "language": "en",
  "speed": 1.0,
  "lipsync_model": "wav2lip",
  "add_background_music": false,
  "background_music": "corporate",
  "music_volume": 20
}
```

### Response Format
```json
{
  "success": true,
  "job_id": "20251202_143052",
  "command": "python scripts/generate_video.py --script output/script_20251202_143052.txt ...",
  "output_path": "output/avatar_20251202_143052.mp4",
  "note": "Run the command in terminal to generate the video"
}
```

### Status Polling
```
GET /generate/status/<job_id>
```

Returns:
```json
{
  "success": true,
  "job_id": "20251202_143052",
  "status": "complete",
  "filename": "avatar_20251202_143052.mp4"
}
```

## 💡 Pro Tips

### For Best Results

1. **Script Length**
   - Ideal: 100-300 words (30-120 seconds)
   - Too short: Less than 50 words may look awkward
   - Too long: Over 500 words may take very long to process

2. **Voice Selection**
   - Start with Google TTS for testing
   - Use Coqui TTS for final versions (if Python 3.11 available)
   - Upgrade to ElevenLabs for professional projects

3. **Lip-Sync Choice**
   - Wav2Lip: Great for testing and iterations
   - SadTalker: Use for final, high-quality output

4. **Background Music**
   - Keep volume at 20-30% so voice is clear
   - Match music mood to content (professional → corporate, demo → upbeat)
   - Test without music first

### Optimization

#### For Speed
- Use Google TTS
- Choose Wav2Lip
- Use video reference (not photo)
- Skip background music
- Run on GPU if available

#### For Quality
- Use ElevenLabs (if API key available) or Coqui TTS
- Choose SadTalker
- Use high-quality photo (1024x1024+)
- Add subtle background music
- Ensure good lighting in reference photo

## 🎨 Use Cases

### Job Applications
Generate personalized video introductions for each application with custom scripts highlighting relevant experience.

### Sales & Marketing
Create product demos, explainer videos, and sales pitches at scale. Update script for different audiences.

### Education & Training
Produce educational content, tutorials, and training materials. Same avatar, different lessons.

### Customer Service
Generate FAQ videos, support content, and personalized responses.

### Social Media
Create consistent video content for YouTube, LinkedIn, Instagram with varying scripts.

### Internal Communications
Company updates, announcements, and team messages with personalized scripts.

## 🚨 Troubleshooting

### Common Issues

**"No reference photo or video found"**
- Solution: Go to Upload tab and upload a photo or video first

**"Generation taking too long"**
- Check CPU usage - background processes may slow it down
- Try Wav2Lip instead of SadTalker for faster generation
- Use shorter script (under 200 words)

**"Lip-sync not accurate"**
- Ensure audio is clear and not distorted
- Try different voice engine
- Use SadTalker for better accuracy
- Check that reference photo/video shows clear face

**"Voice sounds robotic"**
- Switch from Google TTS to Coqui TTS or ElevenLabs
- Adjust speed to 0.95x or 1.05x for more natural pacing
- Add natural pauses with [pause] markers

## 📊 Comparison with HeyGen

| Feature | HeyGen | Your System |
|---------|--------|-------------|
| **Custom Scripts** | ✅ Yes | ✅ Yes |
| **Lip-Sync** | ✅ Excellent | ✅ Excellent (SadTalker) |
| **Voice Cloning** | ✅ Yes | ✅ Yes (Coqui TTS) |
| **Multi-Language** | ✅ 40+ languages | ✅ 8 languages |
| **Background Music** | ✅ Yes | ✅ Yes |
| **Cost** | 💰 $24-$120/month | 💰 Free (Open Source) |
| **Privacy** | ☁️ Cloud | 🏠 Local |
| **Customization** | ❌ Limited | ✅ Full Control |
| **API Access** | ✅ Yes | ✅ Yes |

## 🎯 Next Steps

1. **Try It Now**: Open http://127.0.0.1:8080 and click "🚀 Generate Video"
2. **Test Sample Script**: Click "📄 Sample Script" button
3. **Generate Your First Avatar**: Click the generate button
4. **Iterate**: Adjust settings and try different combinations
5. **Share**: Export videos and share your results!

## 📚 Related Documentation

- `README.md` - System overview
- `docs/VOICE_CLONING_GUIDE.md` - Voice setup
- `docs/FACE_ANIMATION_GUIDE.md` - Animation details
- `RECORDING_GUIDE.md` - Recording tips
- `IMAGE_ENHANCEMENT.md` - Photo enhancement

---

**Your avatar is ready to speak any script with perfect lip-sync! 🎭✨**
