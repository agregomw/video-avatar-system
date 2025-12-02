#!/usr/bin/env python3
"""
Quick Enhancement Examples
Demonstrates common image enhancement workflows
"""

from src.image_enhancer import ImageEnhancer
from pathlib import Path

def main():
    print("=" * 70)
    print("🎨 IMAGE ENHANCEMENT EXAMPLES")
    print("=" * 70)
    print()
    
    # Initialize enhancer
    enhancer = ImageEnhancer()
    
    # Example images (replace with your actual images)
    input_image = "data/face_images/example.jpg"
    output_dir = Path("data/enhanced")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print("Example 1: Quality Enhancement")
    print("-" * 70)
    print("Improves brightness, contrast, and sharpness")
    print(f"Command: enhancer.enhance_image_quality('{input_image}')")
    print()
    
    # enhanced = enhancer.enhance_image_quality(
    #     input_image,
    #     str(output_dir / "enhanced.jpg"),
    #     brightness=1.1,
    #     contrast=1.1,
    #     sharpness=1.2,
    #     color=1.0
    # )
    
    print("Example 2: Background Removal")
    print("-" * 70)
    print("Removes background using AI (U2Net model)")
    print(f"Command: enhancer.remove_background('{input_image}')")
    print()
    
    # no_bg = enhancer.remove_background(
    #     input_image,
    #     str(output_dir / "no_background.png")
    # )
    
    print("Example 3: Resolution Upscaling")
    print("-" * 70)
    print("Increases resolution by 2x, 4x, or 8x")
    print(f"Command: enhancer.upscale_image('{input_image}', scale_factor=2)")
    print()
    
    # upscaled = enhancer.upscale_image(
    #     input_image,
    #     str(output_dir / "upscaled_2x.jpg"),
    #     scale_factor=2
    # )
    
    print("Example 4: Face Detection & Crop")
    print("-" * 70)
    print("Automatically detects and crops to face")
    print(f"Command: enhancer.detect_and_crop_face('{input_image}')")
    print()
    
    # face = enhancer.detect_and_crop_face(
    #     input_image,
    #     str(output_dir / "face_crop.jpg"),
    #     padding=0.3
    # )
    
    print("Example 5: Professional Style")
    print("-" * 70)
    print("Applies professional business style")
    print(f"Command: enhancer.apply_style_transfer('{input_image}', 'professional')")
    print()
    
    # professional = enhancer.apply_style_transfer(
    #     input_image,
    #     'professional',
    #     str(output_dir / "professional.jpg")
    # )
    
    print("Example 6: Complete Enhancement Pipeline")
    print("-" * 70)
    print("Apply multiple enhancements in sequence")
    print()
    
    # Step 1: Remove background
    print("Step 1: Removing background...")
    # no_bg = enhancer.remove_background(input_image)
    
    # Step 2: Enhance quality
    print("Step 2: Enhancing quality...")
    # enhanced = enhancer.enhance_image_quality(
    #     no_bg,
    #     brightness=1.1,
    #     contrast=1.1,
    #     sharpness=1.2
    # )
    
    # Step 3: Upscale
    print("Step 3: Upscaling 2x...")
    # upscaled = enhancer.upscale_image(enhanced, scale_factor=2)
    
    # Step 4: Apply style
    print("Step 4: Applying professional style...")
    # final = enhancer.apply_style_transfer(
    #     upscaled,
    #     'professional',
    #     str(output_dir / "final_enhanced.jpg")
    # )
    
    print()
    print("=" * 70)
    print("✅ EXAMPLES COMPLETE")
    print("=" * 70)
    print()
    print("To run these examples:")
    print("1. Uncomment the code for the examples you want to try")
    print("2. Replace 'example.jpg' with your actual image filename")
    print("3. Run: python examples/enhancement_examples.py")
    print()
    print("Or use the web interface:")
    print("1. Open http://127.0.0.1:8080")
    print("2. Go to '✨ Enhance Images' tab")
    print("3. Select image and choose enhancement")
    print()
    print("Or use the command-line tool:")
    print("  python scripts/enhance_images.py INPUT.jpg --operation enhance")
    print()


if __name__ == '__main__':
    main()
