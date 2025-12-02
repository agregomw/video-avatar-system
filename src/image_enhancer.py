"""
Image and Video Enhancement Module
Provides clothing changes, background removal, upscaling, and style transfer
"""

import os
import cv2
import numpy as np
from pathlib import Path
from typing import Optional, Tuple, Dict, Any
import subprocess

try:
    from PIL import Image, ImageEnhance, ImageFilter
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False
    print("Warning: PIL not available. Install with: pip install Pillow")

try:
    from rembg import remove
    REMBG_AVAILABLE = True
except ImportError:
    REMBG_AVAILABLE = False

try:
    import torch
    from torchvision import transforms
    TORCH_AVAILABLE = True
except ImportError:
    TORCH_AVAILABLE = False

from .config import config


class ImageEnhancer:
    """
    Image and video enhancement with AI-powered tools
    Supports: clothing change, background removal, upscaling, style transfer
    """
    
    def __init__(self):
        self.device = 'cuda' if TORCH_AVAILABLE and torch.cuda.is_available() else 'cpu'
        self.models_loaded = False
        print(f"ImageEnhancer initialized on {self.device}")
    
    def remove_background(
        self,
        image_path: str,
        output_path: str = None,
        alpha_matting: bool = True
    ) -> str:
        """
        Remove background from image
        
        Args:
            image_path: Path to input image
            output_path: Path to save output (auto-generated if None)
            alpha_matting: Use alpha matting for better edges
            
        Returns:
            Path to output image with transparent background
        """
        if not REMBG_AVAILABLE:
            print("Background removal requires rembg. Install with: pip install rembg")
            return image_path
        
        if output_path is None:
            stem = Path(image_path).stem
            output_path = str(Path(image_path).parent / f"{stem}_no_bg.png")
        
        try:
            print(f"Removing background from {image_path}...")
            
            # Read input image
            with open(image_path, 'rb') as input_file:
                input_data = input_file.read()
            
            # Remove background
            output_data = remove(
                input_data,
                alpha_matting=alpha_matting,
                alpha_matting_foreground_threshold=240,
                alpha_matting_background_threshold=10
            )
            
            # Save output
            with open(output_path, 'wb') as output_file:
                output_file.write(output_data)
            
            print(f"✅ Background removed: {output_path}")
            return output_path
            
        except Exception as e:
            print(f"Error removing background: {e}")
            return image_path
    
    def enhance_image_quality(
        self,
        image_path: str,
        output_path: str = None,
        brightness: float = 1.0,
        contrast: float = 1.0,
        sharpness: float = 1.0,
        color: float = 1.0
    ) -> str:
        """
        Enhance image quality with adjustments
        
        Args:
            image_path: Path to input image
            output_path: Path to save output
            brightness: Brightness factor (1.0 = no change)
            contrast: Contrast factor (1.0 = no change)
            sharpness: Sharpness factor (1.0 = no change)
            color: Color saturation factor (1.0 = no change)
            
        Returns:
            Path to enhanced image
        """
        if not PIL_AVAILABLE:
            print("Image enhancement requires Pillow")
            return image_path
        
        if output_path is None:
            stem = Path(image_path).stem
            output_path = str(Path(image_path).parent / f"{stem}_enhanced.png")
        
        try:
            print(f"Enhancing image quality: {image_path}")
            
            # Open image
            img = Image.open(image_path)
            
            # Apply enhancements
            if brightness != 1.0:
                enhancer = ImageEnhance.Brightness(img)
                img = enhancer.enhance(brightness)
            
            if contrast != 1.0:
                enhancer = ImageEnhance.Contrast(img)
                img = enhancer.enhance(contrast)
            
            if sharpness != 1.0:
                enhancer = ImageEnhance.Sharpness(img)
                img = enhancer.enhance(sharpness)
            
            if color != 1.0:
                enhancer = ImageEnhance.Color(img)
                img = enhancer.enhance(color)
            
            # Save enhanced image
            img.save(output_path, quality=95)
            
            print(f"✅ Image enhanced: {output_path}")
            return output_path
            
        except Exception as e:
            print(f"Error enhancing image: {e}")
            return image_path
    
    def upscale_image(
        self,
        image_path: str,
        output_path: str = None,
        scale_factor: int = 2,
        method: str = 'lanczos'
    ) -> str:
        """
        Upscale image resolution
        
        Args:
            image_path: Path to input image
            output_path: Path to save output
            scale_factor: Upscaling factor (2, 4, 8)
            method: Resampling method ('lanczos', 'bicubic', 'nearest')
            
        Returns:
            Path to upscaled image
        """
        if not PIL_AVAILABLE:
            print("Image upscaling requires Pillow")
            return image_path
        
        if output_path is None:
            stem = Path(image_path).stem
            output_path = str(Path(image_path).parent / f"{stem}_upscaled_{scale_factor}x.png")
        
        try:
            print(f"Upscaling image by {scale_factor}x: {image_path}")
            
            # Open image
            img = Image.open(image_path)
            original_size = img.size
            new_size = (original_size[0] * scale_factor, original_size[1] * scale_factor)
            
            # Select resampling method
            resample_methods = {
                'lanczos': Image.Resampling.LANCZOS,
                'bicubic': Image.Resampling.BICUBIC,
                'nearest': Image.Resampling.NEAREST
            }
            resample = resample_methods.get(method, Image.Resampling.LANCZOS)
            
            # Upscale
            img_upscaled = img.resize(new_size, resample)
            
            # Apply sharpening to reduce blur
            img_upscaled = img_upscaled.filter(ImageFilter.SHARPEN)
            
            # Save
            img_upscaled.save(output_path, quality=95)
            
            print(f"✅ Image upscaled from {original_size} to {new_size}: {output_path}")
            return output_path
            
        except Exception as e:
            print(f"Error upscaling image: {e}")
            return image_path
    
    def change_background(
        self,
        image_path: str,
        background_path: str,
        output_path: str = None,
        blur_background: bool = False
    ) -> str:
        """
        Replace or blur background
        
        Args:
            image_path: Path to input image (foreground)
            background_path: Path to background image or 'blur' to blur original
            output_path: Path to save output
            blur_background: If True, blur the background instead of replacing
            
        Returns:
            Path to image with new background
        """
        if output_path is None:
            stem = Path(image_path).stem
            output_path = str(Path(image_path).parent / f"{stem}_new_bg.png")
        
        try:
            print(f"Changing background: {image_path}")
            
            # First, remove background to get foreground
            temp_no_bg = self.remove_background(image_path)
            
            if not PIL_AVAILABLE:
                return temp_no_bg
            
            # Load foreground (with transparency)
            foreground = Image.open(temp_no_bg).convert('RGBA')
            
            if blur_background:
                # Load original and blur it
                background = Image.open(image_path).convert('RGB')
                background = background.filter(ImageFilter.GaussianBlur(radius=20))
                background = background.convert('RGBA')
            else:
                # Load and resize background image
                background = Image.open(background_path).convert('RGBA')
                background = background.resize(foreground.size, Image.Resampling.LANCZOS)
            
            # Composite foreground onto background
            result = Image.alpha_composite(background, foreground)
            
            # Save
            result.save(output_path, quality=95)
            
            # Clean up temp file
            if temp_no_bg != image_path:
                Path(temp_no_bg).unlink(missing_ok=True)
            
            print(f"✅ Background changed: {output_path}")
            return output_path
            
        except Exception as e:
            print(f"Error changing background: {e}")
            return image_path
    
    def apply_virtual_clothing(
        self,
        image_path: str,
        clothing_type: str,
        output_path: str = None
    ) -> str:
        """
        Apply virtual clothing using segmentation
        Note: This is a placeholder for integration with clothing models
        
        Args:
            image_path: Path to input image
            clothing_type: Type of clothing ('suit', 'casual', 'formal', 'business')
            output_path: Path to save output
            
        Returns:
            Path to image with virtual clothing
        """
        if output_path is None:
            stem = Path(image_path).stem
            output_path = str(Path(image_path).parent / f"{stem}_{clothing_type}.png")
        
        print(f"Virtual clothing feature: {clothing_type}")
        print("Note: This feature requires specialized AI models like:")
        print("  - Virtual Try-On models (VITON, VTON-HD)")
        print("  - Human parsing models (LIP, ATR)")
        print("  - Commercial APIs: Fashwell, Vue.ai, ZeeKit")
        print()
        print("For now, returning original image with note.")
        print("To implement, integrate with:")
        print("  1. Human parsing (segment body parts)")
        print("  2. Clothing transfer network")
        print("  3. Style-based generation")
        
        # Create annotated version showing where clothing would be applied
        try:
            if PIL_AVAILABLE:
                img = Image.open(image_path)
                # For now, just copy with metadata
                img.save(output_path, quality=95)
                return output_path
        except Exception as e:
            print(f"Error: {e}")
        
        return image_path
    
    def detect_and_crop_face(
        self,
        image_path: str,
        output_path: str = None,
        padding: float = 0.3
    ) -> str:
        """
        Detect face and crop with padding
        
        Args:
            image_path: Path to input image
            output_path: Path to save cropped face
            padding: Padding around face (0.3 = 30% extra space)
            
        Returns:
            Path to cropped face image
        """
        if output_path is None:
            stem = Path(image_path).stem
            output_path = str(Path(image_path).parent / f"{stem}_face.png")
        
        try:
            print(f"Detecting and cropping face: {image_path}")
            
            # Load image
            img = cv2.imread(image_path)
            if img is None:
                raise ValueError(f"Could not load image: {image_path}")
            
            # Load face cascade
            face_cascade = cv2.CascadeClassifier(
                cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
            )
            
            # Convert to grayscale for detection
            gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            
            # Detect faces
            faces = face_cascade.detectMultiScale(
                gray,
                scaleFactor=1.1,
                minNeighbors=5,
                minSize=(30, 30)
            )
            
            if len(faces) == 0:
                print("No face detected, using original image")
                return image_path
            
            # Use the largest face
            face = max(faces, key=lambda f: f[2] * f[3])
            x, y, w, h = face
            
            # Add padding
            pad_w = int(w * padding)
            pad_h = int(h * padding)
            
            x1 = max(0, x - pad_w)
            y1 = max(0, y - pad_h)
            x2 = min(img.shape[1], x + w + pad_w)
            y2 = min(img.shape[0], y + h + pad_h)
            
            # Crop face
            face_img = img[y1:y2, x1:x2]
            
            # Save
            cv2.imwrite(output_path, face_img)
            
            print(f"✅ Face cropped: {output_path}")
            return output_path
            
        except Exception as e:
            print(f"Error cropping face: {e}")
            return image_path
    
    def apply_style_transfer(
        self,
        image_path: str,
        style: str,
        output_path: str = None
    ) -> str:
        """
        Apply artistic style to image
        
        Args:
            image_path: Path to input image
            style: Style to apply ('professional', 'artistic', 'sketch', 'painting')
            output_path: Path to save styled image
            
        Returns:
            Path to styled image
        """
        if output_path is None:
            stem = Path(image_path).stem
            output_path = str(Path(image_path).parent / f"{stem}_{style}.png")
        
        try:
            print(f"Applying {style} style to: {image_path}")
            
            if not PIL_AVAILABLE:
                return image_path
            
            img = Image.open(image_path)
            
            # Apply basic filters based on style
            if style == 'professional':
                # Enhance contrast and sharpness
                img = ImageEnhance.Contrast(img).enhance(1.2)
                img = ImageEnhance.Sharpness(img).enhance(1.3)
                img = ImageEnhance.Color(img).enhance(0.9)  # Slightly desaturate
                
            elif style == 'artistic':
                # Boost colors and add slight blur
                img = ImageEnhance.Color(img).enhance(1.3)
                img = ImageEnhance.Contrast(img).enhance(1.1)
                
            elif style == 'sketch':
                # Convert to pencil sketch effect
                img = img.convert('L')  # Grayscale
                img = img.filter(ImageFilter.FIND_EDGES)
                img = img.filter(ImageFilter.SMOOTH_MORE)
                
            elif style == 'painting':
                # Oil painting effect
                img = img.filter(ImageFilter.SMOOTH_MORE)
                img = ImageEnhance.Color(img).enhance(1.2)
                img = ImageEnhance.Contrast(img).enhance(1.15)
            
            # Save
            img.save(output_path, quality=95)
            
            print(f"✅ Style applied: {output_path}")
            return output_path
            
        except Exception as e:
            print(f"Error applying style: {e}")
            return image_path
    
    def batch_enhance(
        self,
        input_dir: str,
        output_dir: str,
        operations: list = None
    ) -> list:
        """
        Batch process multiple images
        
        Args:
            input_dir: Directory with input images
            output_dir: Directory to save enhanced images
            operations: List of operations to apply
            
        Returns:
            List of output file paths
        """
        if operations is None:
            operations = ['enhance_quality', 'upscale']
        
        input_path = Path(input_dir)
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        results = []
        
        # Find all images
        image_extensions = ['.jpg', '.jpeg', '.png', '.bmp', '.webp']
        image_files = [
            f for f in input_path.iterdir()
            if f.suffix.lower() in image_extensions
        ]
        
        print(f"Processing {len(image_files)} images...")
        
        for img_file in image_files:
            print(f"\nProcessing: {img_file.name}")
            current_file = str(img_file)
            
            for operation in operations:
                if operation == 'enhance_quality':
                    current_file = self.enhance_image_quality(
                        current_file,
                        str(output_path / f"{img_file.stem}_enhanced{img_file.suffix}")
                    )
                elif operation == 'upscale':
                    current_file = self.upscale_image(
                        current_file,
                        str(output_path / f"{img_file.stem}_upscaled{img_file.suffix}")
                    )
                elif operation == 'remove_bg':
                    current_file = self.remove_background(
                        current_file,
                        str(output_path / f"{img_file.stem}_no_bg.png")
                    )
            
            results.append(current_file)
        
        print(f"\n✅ Batch processing complete: {len(results)} images")
        return results
    
    def replace_background_natural(
        self,
        image_path: str,
        background_path: str,
        output_path: str = None,
        feather_amount: int = 5,
        edge_refinement: bool = True
    ) -> str:
        """
        Replace background with natural edge blending
        
        Args:
            image_path: Path to input image
            background_path: Path to new background image or color (e.g., '#FFFFFF' for white)
            output_path: Path to save output
            feather_amount: Amount of edge feathering (pixels)
            edge_refinement: Apply edge refinement for natural look
            
        Returns:
            Path to output image
        """
        if output_path is None:
            stem = Path(image_path).stem
            output_path = str(Path(image_path).parent / f"{stem}_natural_bg.png")
        
        try:
            import logging
            logger = logging.getLogger(__name__)
            logger.info(f"Starting natural background replacement: {image_path}")
            logger.info(f"Background: {background_path}, Feather: {feather_amount}")
            
            # Remove background to get mask
            temp_no_bg = self.remove_background(image_path)
            logger.info(f"Background removed, temp file: {temp_no_bg}")
            
            if not PIL_AVAILABLE:
                return temp_no_bg
            
            # Load images
            foreground = Image.open(temp_no_bg).convert('RGBA')
            fg_array = np.array(foreground)
            
            # Extract alpha mask
            alpha = fg_array[:, :, 3]
            
            # Feather edges for natural transition
            if feather_amount > 0:
                alpha_img = Image.fromarray(alpha, mode='L')
                # Apply gaussian blur to soften edges
                alpha_img = alpha_img.filter(ImageFilter.GaussianBlur(radius=feather_amount))
                alpha = np.array(alpha_img)
            
            # Refine edges using morphological operations
            if edge_refinement:
                kernel = np.ones((3, 3), np.uint8)
                alpha = cv2.morphologyEx(alpha, cv2.MORPH_CLOSE, kernel)
                alpha = cv2.GaussianBlur(alpha, (5, 5), 0)
            
            # Normalize alpha to 0-1
            alpha_normalized = alpha.astype(np.float32) / 255.0
            
            # Create or load background
            if background_path.startswith('#'):
                # Solid color background
                from PIL import ImageColor
                bg_color = ImageColor.getrgb(background_path)
                logger.info(f"Creating solid color background: {background_path} -> RGB{bg_color}")
                logger.info(f"Foreground size: {foreground.size}")
                background = Image.new('RGB', foreground.size, bg_color)
                logger.info(f"Background created successfully")
            else:
                # Image background
                logger.info(f"Loading background image: {background_path}")
                background = Image.open(background_path).convert('RGB')
                background = background.resize(foreground.size, Image.Resampling.LANCZOS)
                logger.info(f"Background image loaded and resized")
            
            bg_array = np.array(background)
            fg_rgb = fg_array[:, :, :3]
            
            logger.info(f"Blending: foreground shape {fg_rgb.shape}, background shape {bg_array.shape}")
            logger.info(f"Alpha mask: min={alpha_normalized.min():.2f}, max={alpha_normalized.max():.2f}, mean={alpha_normalized.mean():.2f}")
            
            # Blend foreground and background using alpha
            alpha_3channel = np.stack([alpha_normalized] * 3, axis=2)
            blended = (fg_rgb * alpha_3channel + bg_array * (1 - alpha_3channel)).astype(np.uint8)
            
            logger.info(f"Blending complete, saving to: {output_path}")
            
            # Create final image
            result = Image.fromarray(blended, mode='RGB')
            result.save(output_path, quality=95)
            logger.info(f"File saved successfully: {output_path}")
            
            # Clean up
            if temp_no_bg != image_path:
                Path(temp_no_bg).unlink(missing_ok=True)
                logger.info(f"Cleaned up temp file: {temp_no_bg}")
            
            logger.info(f"✅ Natural background replacement complete: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error replacing background: {e}", exc_info=True)
            raise
    
    def adjust_lighting_match(
        self,
        foreground_path: str,
        background_path: str,
        output_path: str = None
    ) -> str:
        """
        Adjust foreground lighting to match background for realistic composition
        
        Args:
            foreground_path: Path to foreground image
            background_path: Path to background image
            output_path: Path to save output
            
        Returns:
            Path to adjusted image
        """
        if output_path is None:
            stem = Path(foreground_path).stem
            output_path = str(Path(foreground_path).parent / f"{stem}_matched.png")
        
        try:
            if not PIL_AVAILABLE:
                return foreground_path
            
            # Load images
            fg = Image.open(foreground_path).convert('RGB')
            bg = Image.open(background_path).convert('RGB')
            
            # Convert to numpy arrays
            fg_array = np.array(fg, dtype=np.float32)
            bg_array = np.array(bg, dtype=np.float32)
            
            # Calculate average color/brightness of background
            bg_mean = bg_array.mean(axis=(0, 1))
            fg_mean = fg_array.mean(axis=(0, 1))
            
            # Calculate adjustment factors
            factors = bg_mean / (fg_mean + 1e-6)
            factors = np.clip(factors, 0.5, 2.0)  # Limit adjustment range
            
            # Apply adjustment
            adjusted = fg_array * factors
            adjusted = np.clip(adjusted, 0, 255).astype(np.uint8)
            
            result = Image.fromarray(adjusted)
            result.save(output_path, quality=95)
            
            print(f"✅ Lighting matched: {output_path}")
            return output_path
            
        except Exception as e:
            print(f"Error matching lighting: {e}")
            return foreground_path
    
    def change_clothing_color(
        self,
        image_path: str,
        output_path: str = None,
        target_color: str = '#000080',  # Navy blue default
        color_shift: float = 0.3
    ) -> str:
        """
        Change clothing color (simple color shift method)
        Note: For full virtual try-on, need specialized models like HR-VITON
        
        Args:
            image_path: Path to input image
            output_path: Path to save output
            target_color: Target color in hex format
            color_shift: Intensity of color shift (0-1)
            
        Returns:
            Path to output image
        """
        if output_path is None:
            stem = Path(image_path).stem
            output_path = str(Path(image_path).parent / f"{stem}_recolored.png")
        
        try:
            if not PIL_AVAILABLE:
                return image_path
            
            print(f"Changing clothing color: {image_path}")
            
            from PIL import ImageColor
            img = Image.open(image_path).convert('RGB')
            img_array = np.array(img, dtype=np.float32)
            
            # Parse target color
            target_rgb = np.array(ImageColor.getrgb(target_color), dtype=np.float32)
            
            # Convert to HSV for better color manipulation
            img_hsv = cv2.cvtColor(img_array.astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)
            
            # Target color in HSV
            target_hsv = cv2.cvtColor(
                np.uint8([[target_rgb]]), 
                cv2.COLOR_RGB2HSV
            )[0][0].astype(np.float32)
            
            # Shift hue towards target in mid-tones (likely clothing area)
            # This is a simple approximation - real virtual try-on needs segmentation
            value_mask = (img_hsv[:, :, 2] > 30) & (img_hsv[:, :, 2] < 220)  # Mid-range brightness
            saturation_mask = img_hsv[:, :, 1] > 20  # Has some color
            
            mask = value_mask & saturation_mask
            
            # Apply color shift where mask is true
            img_hsv[:, :, 0][mask] = (
                img_hsv[:, :, 0][mask] * (1 - color_shift) + 
                target_hsv[0] * color_shift
            )
            
            # Convert back to RGB
            result_array = cv2.cvtColor(img_hsv.astype(np.uint8), cv2.COLOR_HSV2RGB)
            result = Image.fromarray(result_array)
            result.save(output_path, quality=95)
            
            print(f"✅ Color changed: {output_path}")
            print(f"Note: For full virtual try-on, consider using specialized models")
            return output_path
            
        except Exception as e:
            print(f"Error changing color: {e}")
            return image_path
