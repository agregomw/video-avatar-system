#!/usr/bin/env python3
"""
Image Enhancement Script
Command-line tool for enhancing images with various operations
"""

import os
import sys
import argparse
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.image_enhancer import ImageEnhancer


def main():
    parser = argparse.ArgumentParser(description='Enhance images for video avatar system')
    
    parser.add_argument('input', help='Input image or directory')
    parser.add_argument('--output', '-o', help='Output path')
    parser.add_argument('--operation', '-op', 
                       choices=['enhance', 'upscale', 'remove_bg', 'change_bg', 
                               'face_crop', 'style', 'clothing', 'all'],
                       default='enhance',
                       help='Enhancement operation to perform')
    
    # Enhancement options
    parser.add_argument('--brightness', type=float, default=1.0,
                       help='Brightness factor (1.0 = no change)')
    parser.add_argument('--contrast', type=float, default=1.0,
                       help='Contrast factor (1.0 = no change)')
    parser.add_argument('--sharpness', type=float, default=1.0,
                       help='Sharpness factor (1.0 = no change)')
    parser.add_argument('--color', type=float, default=1.0,
                       help='Color saturation (1.0 = no change)')
    
    # Upscaling options
    parser.add_argument('--scale', type=int, default=2,
                       choices=[2, 4, 8],
                       help='Upscaling factor')
    parser.add_argument('--method', default='lanczos',
                       choices=['lanczos', 'bicubic', 'nearest'],
                       help='Upscaling method')
    
    # Background options
    parser.add_argument('--background', help='Background image path')
    parser.add_argument('--blur-bg', action='store_true',
                       help='Blur background instead of replacing')
    
    # Style options
    parser.add_argument('--style', default='professional',
                       choices=['professional', 'artistic', 'sketch', 'painting'],
                       help='Style to apply')
    
    # Clothing options
    parser.add_argument('--clothing', default='suit',
                       choices=['suit', 'casual', 'formal', 'business'],
                       help='Virtual clothing type')
    
    # Batch processing
    parser.add_argument('--batch', action='store_true',
                       help='Process directory of images')
    
    args = parser.parse_args()
    
    # Initialize enhancer
    enhancer = ImageEnhancer()
    
    print("=" * 70)
    print("🎨 IMAGE ENHANCEMENT TOOL")
    print("=" * 70)
    print()
    
    # Check if input exists
    if not Path(args.input).exists():
        print(f"❌ Error: Input not found: {args.input}")
        return
    
    # Batch processing
    if args.batch or Path(args.input).is_dir():
        output_dir = args.output or str(Path(args.input).parent / 'enhanced')
        
        operations = []
        if args.operation == 'all':
            operations = ['enhance_quality', 'upscale', 'remove_bg']
        elif args.operation == 'enhance':
            operations = ['enhance_quality']
        elif args.operation == 'upscale':
            operations = ['upscale']
        elif args.operation == 'remove_bg':
            operations = ['remove_bg']
        
        results = enhancer.batch_enhance(args.input, output_dir, operations)
        
        print()
        print(f"✅ Processed {len(results)} images")
        print(f"📁 Output directory: {output_dir}")
        return
    
    # Single image processing
    input_path = args.input
    output_path = args.output
    
    print(f"Input: {input_path}")
    print(f"Operation: {args.operation}")
    print()
    
    try:
        if args.operation == 'enhance':
            output = enhancer.enhance_image_quality(
                input_path,
                output_path,
                brightness=args.brightness,
                contrast=args.contrast,
                sharpness=args.sharpness,
                color=args.color
            )
            
        elif args.operation == 'upscale':
            output = enhancer.upscale_image(
                input_path,
                output_path,
                scale_factor=args.scale,
                method=args.method
            )
            
        elif args.operation == 'remove_bg':
            output = enhancer.remove_background(
                input_path,
                output_path
            )
            
        elif args.operation == 'change_bg':
            if not args.background and not args.blur_bg:
                print("❌ Error: --background or --blur-bg required for change_bg operation")
                return
            
            output = enhancer.change_background(
                input_path,
                args.background,
                output_path,
                blur_background=args.blur_bg
            )
            
        elif args.operation == 'face_crop':
            output = enhancer.detect_and_crop_face(
                input_path,
                output_path
            )
            
        elif args.operation == 'style':
            output = enhancer.apply_style_transfer(
                input_path,
                args.style,
                output_path
            )
            
        elif args.operation == 'clothing':
            output = enhancer.apply_virtual_clothing(
                input_path,
                args.clothing,
                output_path
            )
            
        elif args.operation == 'all':
            # Apply multiple enhancements
            print("Applying all enhancements...")
            
            # 1. Face crop
            output = enhancer.detect_and_crop_face(input_path)
            
            # 2. Remove background
            output = enhancer.remove_background(output)
            
            # 3. Enhance quality
            output = enhancer.enhance_image_quality(
                output,
                brightness=1.1,
                contrast=1.1,
                sharpness=1.2
            )
            
            # 4. Upscale
            output = enhancer.upscale_image(output, scale_factor=args.scale)
            
            # 5. Apply style
            output = enhancer.apply_style_transfer(output, args.style)
            
            if output_path:
                # Move final output to desired location
                import shutil
                shutil.move(output, output_path)
                output = output_path
        
        print()
        print("=" * 70)
        print("✅ ENHANCEMENT COMPLETE")
        print("=" * 70)
        print(f"Output: {output}")
        
    except Exception as e:
        print()
        print("=" * 70)
        print("❌ ERROR")
        print("=" * 70)
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == '__main__':
    main()
