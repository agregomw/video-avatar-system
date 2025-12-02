# 🌐 Web Interface User Guide

## Quick Start

### Launch the Web UI:

```bash
cd /home/mikeg
source venv/bin/activate
python web_interface.py
```

Or use the launcher:
```bash
bash start_web_ui.sh
```

Then open your browser to: **http://localhost:5000**

---

## Features

### 1. 📤 Upload Tab
- **Upload Photo**: Drag & drop your professional headshot
- **Upload Video**: Upload a reference video of yourself
- **Upload Voice**: Upload pre-recorded voice samples

### 2. 🎥 Record Tab
- **Video Recording**: Record directly from your webcam
- **Voice Recording**: Record audio from your microphone
- **Built-in preview**: See yourself while recording

### 3. 📝 Practice Script Tab
- **Professional Interview Script**: Complete 5-minute script
- **Mannerisms Guide**: Instructions for natural movements
- **Customizable**: Edit with your information
- **Copy to Clipboard**: Easy to use while recording

### 4. 🚀 Generate Video Tab
- **Text Input**: Enter your script
- **One-Click Generation**: Creates your avatar video
- **Progress Tracking**: See status of generation

---

## Practice Script Includes:

✅ **Introduction** - Confident, friendly opening
✅ **Background & Experience** - Professional history
✅ **Key Strengths** - Skills and capabilities
✅ **Why This Company** - Genuine interest
✅ **Collaboration Skills** - Team-oriented
✅ **Growth Mindset** - Learning and development
✅ **Problem-Solving Example** - STAR method
✅ **Questions** - Thoughtful engagement
✅ **Closing** - Grateful and confident

## Mannerisms Captured:

### Facial Expressions:
- Genuine smiles
- Thoughtful looks
- Enthusiasm
- Professional demeanor

### Hand Gestures:
- Natural emphasis
- Counting on fingers
- Open palm gestures
- Descriptive movements

### Body Language:
- Forward lean (engagement)
- Good posture
- Natural nods
- Open stance

---

## Step-by-Step Recording Process

### Option 1: Using the Web Interface

1. **Go to Record Tab**
2. **Click "Start Video"** - Records video and audio together
3. **Read the practice script** naturally (2-5 minutes)
4. **Click "Stop Video"** - Automatically saves
5. **Done!** Your recording is ready

### Option 2: Upload Existing Files

1. **Go to Upload Tab**
2. **Drag & drop** your photo/video
3. **Upload** voice sample (optional)
4. **Done!**

---

## Tips for Best Results

### Before Recording:
- [ ] Read the practice script 2-3 times
- [ ] Customize with your information
- [ ] Check lighting (soft, front-facing)
- [ ] Test camera angle (eye level)
- [ ] Wear professional attire
- [ ] Choose quiet location

### During Recording:
- [ ] Speak naturally (imagine talking to a friend)
- [ ] Use natural hand gestures
- [ ] Maintain eye contact with camera
- [ ] Take natural pauses
- [ ] Show genuine emotions
- [ ] Smile and be yourself

### For Photos:
- [ ] Professional headshot
- [ ] Front-facing
- [ ] Good lighting
- [ ] Neutral expression or slight smile
- [ ] High resolution (720p+)
- [ ] Clean background

---

## Generating Your Video

### From the Web Interface:

1. **Go to Generate Tab**
2. **Enter your script** (or use the example)
3. **Click "Generate Video"**
4. **Copy the command** shown
5. **Run in terminal** to generate

### From Terminal:

```bash
cd /home/mikeg
source venv/bin/activate

python scripts/generate_video.py \
    --script your_script.txt \
    --reference-image data/face_images/portrait.jpg \
    --output output/my_video.mp4 \
    --method sadtalker
```

---

## Troubleshooting

### "Web interface won't start"
```bash
pip install flask
```

### "Camera not detected"
- Check camera is connected
- Grant browser camera permissions
- Try a different browser (Chrome works best)

### "Can't upload files"
- Check file size (< 100MB recommended)
- Ensure correct file format
- Try uploading from terminal

### "Recording is choppy"
- Close other applications
- Reduce recording quality
- Check system resources

---

## Access from Windows

The web interface runs in WSL but is accessible from Windows!

**Open in Windows browser:**
- http://localhost:5000
- http://127.0.0.1:5000

**Or from WSL:**
```bash
wsl bash -c "cd /home/mikeg && source venv/bin/activate && python web_interface.py"
```

---

## Security Note

The web interface runs locally on your computer only. Your recordings are stored in:
- Photos: `data/face_images/`
- Videos: `data/reference_videos/`
- Voice: `data/voice_samples/`
- Output: `output/`

No data is sent to external servers (except when using commercial APIs like ElevenLabs/D-ID).

---

## Advanced: Customization

### Edit the Practice Script:
1. Open `web_interface.py`
2. Find the `PRACTICE_SCRIPT` variable
3. Customize the text
4. Restart the server

### Change Port:
```python
app.run(debug=True, host='0.0.0.0', port=8080)  # Change 5000 to 8080
```

---

## Quick Reference

| Feature | URL | Description |
|---------|-----|-------------|
| Dashboard | http://localhost:5000 | Main interface |
| Upload | http://localhost:5000 (Upload tab) | Upload files |
| Record | http://localhost:5000 (Record tab) | Record video/voice |
| Script | http://localhost:5000 (Script tab) | View practice script |
| Generate | http://localhost:5000 (Generate tab) | Create video |

---

**Enjoy creating your professional avatar videos!** 🎬✨
