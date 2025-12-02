#!/usr/bin/env python3
"""
Record Video Script
Record video samples for face animation reference
"""

import sys
import cv2
from pathlib import Path
from datetime import datetime
import argparse

print("🎥 Video Recording Tool")
print("=" * 60)

def record_video(output_path: str, duration: int = 30, fps: int = 25):
    """Record video from webcam"""
    
    # Initialize webcam
    print("\n📹 Initializing webcam...")
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("❌ Error: Could not open webcam")
        print("\n💡 Troubleshooting:")
        print("  - Check if webcam is connected")
        print("  - Make sure no other application is using the camera")
        print("  - Try running: ls /dev/video*")
        return False
    
    # Get video properties
    frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    
    print(f"✓ Webcam initialized: {frame_width}x{frame_height}")
    print(f"📊 Recording for {duration} seconds at {fps} FPS")
    
    # Define codec and create VideoWriter
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_path, fourcc, fps, (frame_width, frame_height))
    
    print("\n🎬 Starting recording in:")
    import time
    for i in range(3, 0, -1):
        print(f"  {i}...")
        time.sleep(1)
    
    print("🔴 RECORDING NOW!")
    print("\n💡 Tips:")
    print("  - Look at the camera")
    print("  - Keep good lighting")
    print("  - Stay centered in frame")
    print("  - Use neutral expression or slight smile")
    print(f"\n  Recording will stop in {duration} seconds...")
    print("  Press 'q' to stop early\n")
    
    start_time = time.time()
    frame_count = 0
    
    try:
        while True:
            ret, frame = cap.read()
            
            if not ret:
                print("❌ Error: Failed to capture frame")
                break
            
            # Display the frame
            cv2.imshow('Recording... (Press Q to stop)', frame)
            
            # Write frame to file
            out.write(frame)
            frame_count += 1
            
            # Check if duration exceeded
            elapsed = time.time() - start_time
            if elapsed >= duration:
                break
            
            # Check for 'q' key press
            if cv2.waitKey(1) & 0xFF == ord('q'):
                print("\n⏹️  Recording stopped by user")
                break
            
    except KeyboardInterrupt:
        print("\n⏹️  Recording interrupted")
    
    finally:
        # Release everything
        cap.release()
        out.release()
        cv2.destroyAllWindows()
        
        elapsed = time.time() - start_time
        print(f"\n✅ Recording complete!")
        print(f"📁 Output: {output_path}")
        print(f"⏱️  Duration: {elapsed:.1f} seconds")
        print(f"🎞️  Frames: {frame_count}")
        print(f"📊 File size: {Path(output_path).stat().st_size / (1024*1024):.2f} MB")
        
    return True


def main():
    parser = argparse.ArgumentParser(description='Record video for face animation reference')
    parser.add_argument('--duration', type=int, default=30, help='Recording duration in seconds')
    parser.add_argument('--fps', type=int, default=25, help='Frames per second')
    parser.add_argument('--output', help='Output video path')
    
    args = parser.parse_args()
    
    # Create output path
    if args.output:
        output_path = args.output
    else:
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_dir = Path('data/reference_videos')
        output_dir.mkdir(parents=True, exist_ok=True)
        output_path = str(output_dir / f'reference_{timestamp}.mp4')
    
    # Record video
    success = record_video(output_path, args.duration, args.fps)
    
    if success:
        print("\n" + "=" * 60)
        print("🎉 Video recorded successfully!")
        print("\n💡 Next steps:")
        print("  1. Review the video quality")
        print("  2. Use this video with Wav2Lip face animation")
        print("  3. Or extract a frame for SadTalker:")
        print(f"     ffmpeg -i {output_path} -ss 00:00:02 -frames:v 1 photo.jpg")
        print("=" * 60)
    else:
        print("\n❌ Recording failed. Please check the error messages above.")


if __name__ == '__main__':
    main()
