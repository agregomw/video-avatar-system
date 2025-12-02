# 🎙️ Recording Guide - Create Your Avatar

## Quick Start: 2 Simple Steps

### Step 1: Record Your Voice (10-20 minutes)
### Step 2: Record Your Face Video OR Take a Photo

---

## 📝 Option A: Record Voice Samples (Recommended for Quality)

### For Advanced Voice Cloning (Optional - Future Enhancement):

```bash
# Activate environment
cd /home/mikeg
source venv/bin/activate

# Record 10 minutes of voice samples
python scripts/record_voice.py --duration 600 --output data/voice_samples/my_voice.wav
```

**What to say during recording:**
- Read from a book or article
- Speak naturally at normal pace
- Include varied sentences and emotions
- Record in a quiet room
- Speak for 10-30 minutes total for best results

---

## 🎥 Option B: Quick Method - Take a Professional Photo

**This is the easiest method for getting started!**

### Requirements:
- Professional headshot photo
- Front-facing, looking at camera
- Good lighting (soft, no harsh shadows)
- Neutral expression or slight smile
- High resolution (720p or higher)
- Clean background

### Steps:
1. Take or find your professional photo
2. Save it as: `data/face_images/portrait.jpg`

**From Windows:**
```powershell
# Copy your photo to the project
copy "C:\path\to\your\photo.jpg" "\\wsl.localhost\Ubuntu\home\mikeg\data\face_images\portrait.jpg"
```

**Or navigate and drag-drop:**
```powershell
explorer.exe \\wsl.localhost\Ubuntu\home\mikeg\data\face_images\
```

---

## 🎬 Option C: Record Reference Video (Alternative Method)

### Install OpenCV first:

```bash
cd /home/mikeg
source venv/bin/activate
pip install opencv-python
```

### Record video:

```bash
# Record 30 seconds of video
python scripts/record_video.py --duration 30 --output data/reference_videos/my_face.mp4
```

**Tips during recording:**
- Look directly at the camera
- Good lighting is crucial
- Stay centered in frame
- Slight movements are okay
- Neutral expression or talk naturally
- Press 'q' to stop early

---

## 🚀 Complete Recording Workflow

### Method 1: Photo-Based (EASIEST - Recommended for Beginners)

```bash
# 1. Add your professional photo
explorer.exe \\wsl.localhost\Ubuntu\home\mikeg\data\face_images\

# 2. Name it portrait.jpg

# 3. You're ready to generate videos!
```

### Method 2: Video-Based (More Dynamic)

```bash
# 1. Activate environment
cd /home/mikeg
source venv/bin/activate

# 2. Install OpenCV
pip install opencv-python

# 3. Record reference video
python scripts/record_video.py --duration 30

# 4. Video saved to data/reference_videos/
```

---

## 💡 What You Actually Need RIGHT NOW

**Minimum to generate your first video:**
1. ✅ A professional photo (easiest!)
   - Just copy a JPG to `data/face_images/portrait.jpg`
   
2. ⏳ Install face animation (one-time setup, ~10 minutes)
   - See INSTALLATION_GUIDE.md

**Optional for later:**
- Voice samples (for custom voice cloning)
- Reference video (for Wav2Lip method)

---

## 🎯 Quick Test - Generate Your First Video

### Once you have a photo:

```bash
cd /home/mikeg
source venv/bin/activate

# Generate video from example script
python scripts/generate_video.py \
    --script examples/sample_script.txt \
    --reference-image data/face_images/portrait.jpg \
    --output output/my_first_video.mp4 \
    --method sadtalker
```

---

## 📋 Complete Step-by-Step Checklist

- [ ] **Step 1**: Get or take a professional photo
- [ ] **Step 2**: Save photo as `data/face_images/portrait.jpg`
- [ ] **Step 3**: Install face animation models (SadTalker or Wav2Lip)
- [ ] **Step 4**: Write your script or use example
- [ ] **Step 5**: Generate your video!

---

## 🛠️ Troubleshooting

### "I don't have a good photo"
- Use your phone's front camera in good lighting
- Position yourself centered
- Use portrait mode if available
- Make sure it's at least 720p resolution

### "record_voice.py fails"
- It requires `pyaudio` which needs system dependencies
- **Alternative**: Skip voice recording for now
- Use default TTS voices (already working!)

### "record_video.py fails"
- Requires `opencv-python`: `pip install opencv-python`
- Check webcam is connected: `ls /dev/video*`
- **Alternative**: Use a photo instead!

---

## 🎬 Ready to Generate?

Once you have `data/face_images/portrait.jpg`:

```bash
# Check you're ready
python check_status.py

# Generate test video
python scripts/generate_video.py --help
```

---

## 💡 Pro Tips

1. **Start Simple**: Just use a photo first
2. **Good Lighting**: Most important factor
3. **Professional Look**: Dress as you would for interview
4. **Clean Background**: Solid color or office setting
5. **Test First**: Generate short 30-second test before final video

---

**Need help?** Check:
- `README.md` - Full documentation
- `TEST_SUMMARY.md` - Quick start guide
- `check_status.py` - System status check
