# Image and Video Enhancement Features

## 🎨 Overview

The Video Avatar System now includes powerful image and video enhancement features to improve the quality and appearance of your training materials and generated avatars.

## ✨ Features

### 1. **Quality Enhancement**
Improve overall image quality with adjustable parameters:
- **Brightness**: Adjust image brightness (0.5 - 2.0)
- **Contrast**: Enhance or reduce contrast (0.5 - 2.0)
- **Sharpness**: Make images sharper or softer (0.5 - 2.0)
- **Color Saturation**: Boost or reduce color intensity (0.5 - 2.0)

**Best for**: Fixing lighting issues, improving clarity, adjusting colors

### 2. **Resolution Upscaling**
Increase image resolution without losing quality:
- **2x**: Double the resolution
- **4x**: Quadruple the resolution
- **8x**: 8 times original resolution

**Best for**: Low-resolution photos, preparing for large displays

### 3. **Background Removal**
AI-powered background removal:
- Removes background completely
- Creates transparent PNG
- Uses alpha matting for smooth edges
- Perfect for compositing

**Best for**: Creating professional headshots, preparing for custom backgrounds

### 4. **Background Replacement**
Change or blur backgrounds:
- Replace with custom image
- Blur existing background
- Automatic foreground/background separation

**Best for**: Virtual office backgrounds, professional environments

### 5. **Face Detection & Cropping**
Automatically detect and crop to face:
- Uses OpenCV face detection
- Adjustable padding around face
- Centers face in frame

**Best for**: Creating consistent headshots, preparing training data

### 6. **Style Transfer**
Apply artistic styles to images:
- **Professional**: Enhanced business look (better contrast, reduced saturation)
- **Artistic**: Vibrant, colorful appearance
- **Sketch**: Pencil drawing effect
- **Painting**: Oil painting effect

**Best for**: Creative presentations, artistic avatars

### 7. **Virtual Clothing** (Coming Soon)
Change clothing in images:
- Professional suits
- Business casual
- Formal attire
- Custom outfits

**Note**: This feature requires specialized AI models. See implementation notes below.

## 🚀 Quick Start

### Web Interface

1. Navigate to the **✨ Enhance Images** tab
2. Select an image from your uploaded photos
3. Choose an enhancement operation
4. Adjust parameters (if applicable)
5. Click **✨ Enhance Image**
6. View results in **Enhanced Images** section

### Command Line

```bash
# Basic usage
python scripts/enhance_images.py input.jpg --operation enhance

# Enhance quality with custom settings
python scripts/enhance_images.py photo.jpg --operation enhance \
    --brightness 1.2 --contrast 1.1 --sharpness 1.3

# Upscale image 4x
python scripts/enhance_images.py photo.jpg --operation upscale --scale 4

# Remove background
python scripts/enhance_images.py photo.jpg --operation remove_bg

# Crop to face
python scripts/enhance_images.py photo.jpg --operation face_crop

# Apply professional style
python scripts/enhance_images.py photo.jpg --operation style --style professional

# Change background (blur)
python scripts/enhance_images.py photo.jpg --operation change_bg --blur-bg

# Change background (replace)
python scripts/enhance_images.py photo.jpg --operation change_bg \
    --background office_background.jpg

# Apply all enhancements
python scripts/enhance_images.py photo.jpg --operation all --scale 2

# Batch process directory
python scripts/enhance_images.py input_dir/ --batch --output output_dir/
```

## 📦 Installation

### Core Dependencies (Already Installed)
```bash
pip install Pillow opencv-python numpy
```

### Background Removal (Optional)
```bash
pip install rembg
```

This will download the U2Net model (~176MB) for background removal.

### Advanced Features (Optional)
For GPU acceleration and advanced features:
```bash
pip install torch torchvision
```

## 🎯 Best Practices

### For Training Photos
1. **Remove background** first for clean extraction
2. **Crop to face** to focus on important features
3. **Enhance quality** with moderate settings:
   - Brightness: 1.1
   - Contrast: 1.1
   - Sharpness: 1.2
4. **Upscale** if resolution is low (< 512px)

### For Professional Avatars
1. Start with high-quality source
2. Apply **professional style** for business look
3. **Change background** to office setting
4. **Enhance quality** for final polish

### For Artistic Projects
1. **Remove background** for compositing
2. Apply **artistic** or **painting** style
3. Boost color saturation (1.3 - 1.5)
4. Experiment with different backgrounds

## 🔧 Configuration

The ImageEnhancer class can be configured programmatically:

```python
from src.image_enhancer import ImageEnhancer

# Initialize
enhancer = ImageEnhancer()

# Enhance quality
enhancer.enhance_image_quality(
    'input.jpg',
    'output.jpg',
    brightness=1.2,
    contrast=1.1,
    sharpness=1.3,
    color=1.0
)

# Remove background
enhancer.remove_background(
    'input.jpg',
    'output_no_bg.png',
    alpha_matting=True
)

# Upscale
enhancer.upscale_image(
    'input.jpg',
    'output_4x.jpg',
    scale_factor=4,
    method='lanczos'
)

# Change background
enhancer.change_background(
    'input.jpg',
    'background.jpg',
    'output.jpg',
    blur_background=False
)

# Face crop
enhancer.detect_and_crop_face(
    'input.jpg',
    'face.jpg',
    padding=0.3
)

# Style transfer
enhancer.apply_style_transfer(
    'input.jpg',
    'professional',
    'output.jpg'
)

# Batch processing
enhancer.batch_enhance(
    'input_dir/',
    'output_dir/',
    operations=['enhance_quality', 'upscale', 'remove_bg']
)
```

## 🎨 Virtual Clothing Integration

The virtual clothing feature is implemented but requires additional AI models. Here are integration options:

### Open Source Models

1. **VITON-HD** (Virtual Try-On)
   ```bash
   git clone https://github.com/shadow2496/VITON-HD.git
   # Follow setup instructions
   ```

2. **Human Parsing (LIP/ATR)**
   ```bash
   git clone https://github.com/GoGoDuck912/Self-Correction-Human-Parsing.git
   ```

### Commercial APIs

1. **Fashwell API**: Fashion and clothing recognition
2. **Vue.ai**: Virtual try-on and styling
3. **ZeeKit**: Virtual fitting room API

### Implementation Steps

1. Install chosen model/API
2. Update `apply_virtual_clothing()` in `src/image_enhancer.py`
3. Add clothing assets to `data/clothing/` directory
4. Configure clothing options in web interface

## 📁 File Structure

```
video_avatar_system/
├── src/
│   └── image_enhancer.py        # Enhancement module
├── scripts/
│   └── enhance_images.py        # CLI tool
├── data/
│   ├── face_images/             # Input photos
│   ├── enhanced/                # Enhanced outputs
│   └── backgrounds/             # Background images
└── templates/
    └── index.html               # Web interface (with Enhancement tab)
```

## 🔍 Troubleshooting

### Background Removal Not Working
```bash
# Install rembg
pip install rembg

# Test installation
python -c "from rembg import remove; print('OK')"
```

### Low Quality Upscaling
- Try different methods: `lanczos` (best), `bicubic`, `nearest`
- Apply sharpening after upscaling
- Use multiple 2x upscales instead of one 8x

### Face Detection Fails
- Ensure good lighting
- Face should be clearly visible
- Try different photos
- Use OpenCV's deep learning model for better detection

### Memory Issues with Large Images
- Process images in smaller batches
- Reduce scale factor
- Close other applications
- Use CPU instead of GPU for large images

## 🚀 Advanced Usage

### Custom Background Library

Create a backgrounds directory:
```bash
mkdir -p data/backgrounds
# Add office.jpg, blur.jpg, studio.jpg, etc.
```

Use in code:
```python
enhancer.change_background(
    'photo.jpg',
    'data/backgrounds/office.jpg',
    'output.jpg'
)
```

### Batch Enhancement Pipeline

```python
from pathlib import Path
from src.image_enhancer import ImageEnhancer

enhancer = ImageEnhancer()

# Process all training photos
input_dir = Path('data/face_images')
output_dir = Path('data/face_images_enhanced')

for img_path in input_dir.glob('*.jpg'):
    # Remove background
    no_bg = enhancer.remove_background(str(img_path))
    
    # Enhance quality
    enhanced = enhancer.enhance_image_quality(
        no_bg,
        brightness=1.1,
        contrast=1.1,
        sharpness=1.2
    )
    
    # Upscale 2x
    final = enhancer.upscale_image(
        enhanced,
        str(output_dir / img_path.name),
        scale_factor=2
    )
    
    print(f"Processed: {img_path.name}")
```

### Video Enhancement

While the current implementation focuses on images, video enhancement can be done frame-by-frame:

```python
import cv2

def enhance_video(input_path, output_path):
    cap = cv2.VideoCapture(input_path)
    fps = cap.get(cv2.CAP_PROP_FPS)
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))
    
    enhancer = ImageEnhancer()
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        # Save frame temporarily
        cv2.imwrite('temp_frame.jpg', frame)
        
        # Enhance frame
        enhanced = enhancer.enhance_image_quality('temp_frame.jpg')
        
        # Read enhanced frame
        enhanced_frame = cv2.imread(enhanced)
        out.write(enhanced_frame)
    
    cap.release()
    out.release()
```

## 📚 Resources

- [Pillow Documentation](https://pillow.readthedocs.io/)
- [rembg GitHub](https://github.com/danielgatis/rembg)
- [OpenCV Tutorials](https://docs.opencv.org/master/d6/d00/tutorial_py_root.html)
- [U2Net Paper](https://arxiv.org/abs/2005.09007) (Background removal)

## 🎯 Next Steps

1. **Install rembg** for background removal:
   ```bash
   pip install rembg
   ```

2. **Try enhancements** on your training photos

3. **Experiment with styles** to find your preferred look

4. **Create background library** for virtual environments

5. **Set up batch processing** for multiple images

6. **(Optional) Integrate virtual clothing** APIs for advanced features

## 💡 Tips

- **Start subtle**: Use enhancement factors close to 1.0 and adjust gradually
- **Test on copies**: Always keep originals unchanged
- **Batch similar**: Process similar images with same settings
- **GPU acceleration**: Install PyTorch with CUDA for faster processing
- **Quality over quantity**: Better to have fewer high-quality enhanced images
