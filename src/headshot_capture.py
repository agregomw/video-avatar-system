"""
Headshot Capture and Enhancement Module
Real-time webcam capture with professional headshot tools
"""

import cv2
import numpy as np
from pathlib import Path
from typing import Optional, Tuple, Dict, Any
from datetime import datetime

try:
    from PIL import Image, ImageEnhance, ImageFilter
    PIL_AVAILABLE = True
except ImportError:
    PIL_AVAILABLE = False


class HeadshotCapture:
    """
    Professional headshot capture with real-time preview and enhancements
    """
    
    def __init__(self, output_dir: str = "data/headshots"):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.camera = None
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        self.eye_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_eye.xml'
        )
        
    def start_camera(self, camera_index: int = 0) -> bool:
        """Start the camera"""
        try:
            self.camera = cv2.VideoCapture(camera_index)
            if not self.camera.isOpened():
                return False
            
            # Set camera properties for better quality
            self.camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
            self.camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
            self.camera.set(cv2.CAP_PROP_FPS, 30)
            
            return True
        except Exception as e:
            print(f"Error starting camera: {e}")
            return False
    
    def stop_camera(self):
        """Stop the camera"""
        if self.camera:
            self.camera.release()
            self.camera = None
    
    def detect_face_and_guidelines(self, frame: np.ndarray) -> Tuple[np.ndarray, Dict]:
        """
        Detect face and draw professional guidelines
        Returns: (annotated_frame, face_info)
        """
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = self.face_cascade.detectMultiScale(
            gray, scaleFactor=1.1, minNeighbors=5, minSize=(100, 100)
        )
        
        h, w = frame.shape[:2]
        annotated = frame.copy()
        face_info = {'detected': False, 'centered': False, 'quality': 'poor'}
        
        # Draw center guidelines (Rule of thirds)
        # Vertical center
        cv2.line(annotated, (w // 2, 0), (w // 2, h), (255, 255, 255), 1, cv2.LINE_AA)
        # Horizontal thirds
        cv2.line(annotated, (0, h // 3), (w, h // 3), (255, 255, 255), 1, cv2.LINE_AA)
        cv2.line(annotated, (0, 2 * h // 3), (w, 2 * h // 3), (255, 255, 255), 1, cv2.LINE_AA)
        
        # Draw ideal face area (centered, upper third)
        ideal_w = w // 3
        ideal_h = h // 3
        ideal_x = (w - ideal_w) // 2
        ideal_y = h // 4
        cv2.rectangle(annotated, (ideal_x, ideal_y), 
                     (ideal_x + ideal_w, ideal_y + ideal_h),
                     (0, 255, 0), 2)
        
        if len(faces) > 0:
            face_info['detected'] = True
            
            # Use the largest face
            face = max(faces, key=lambda f: f[2] * f[3])
            x, y, fw, fh = face
            
            # Check if face is in ideal position
            face_center_x = x + fw // 2
            face_center_y = y + fh // 2
            
            is_centered_x = abs(face_center_x - w // 2) < w * 0.1
            is_centered_y = ideal_y < face_center_y < (ideal_y + ideal_h)
            
            face_info['centered'] = is_centered_x and is_centered_y
            
            # Draw face rectangle
            color = (0, 255, 0) if face_info['centered'] else (0, 255, 255)
            cv2.rectangle(annotated, (x, y), (x + fw, y + fh), color, 2)
            
            # Detect eyes for quality check
            roi_gray = gray[y:y+fh, x:x+fw]
            eyes = self.eye_cascade.detectMultiScale(roi_gray, 1.1, 5)
            
            # Quality assessment
            if len(eyes) >= 2 and face_info['centered']:
                face_info['quality'] = 'excellent'
                cv2.putText(annotated, "Perfect! Press SPACE to capture", 
                           (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            elif face_info['centered']:
                face_info['quality'] = 'good'
                cv2.putText(annotated, "Good position - Press SPACE", 
                           (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
            else:
                face_info['quality'] = 'fair'
                cv2.putText(annotated, "Center your face in the green box", 
                           (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 165, 255), 2)
            
            # Add position hints
            if face_center_x < w // 2 - w * 0.1:
                cv2.putText(annotated, "Move right ->", 
                           (20, h - 60), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
            elif face_center_x > w // 2 + w * 0.1:
                cv2.putText(annotated, "<- Move left", 
                           (w - 200, h - 60), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
            
            if face_center_y < ideal_y:
                cv2.putText(annotated, "Move down", 
                           (w // 2 - 80, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
            elif face_center_y > ideal_y + ideal_h:
                cv2.putText(annotated, "Move up", 
                           (w // 2 - 70, h - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
            
        else:
            cv2.putText(annotated, "No face detected - Position yourself", 
                       (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
        
        # Add instructions
        cv2.putText(annotated, "SPACE: Capture | Q: Quit", 
                   (20, h - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        return annotated, face_info
    
    def apply_real_time_enhancements(self, frame: np.ndarray, 
                                     brightness: float = 1.1,
                                     contrast: float = 1.1,
                                     saturation: float = 1.0) -> np.ndarray:
        """Apply real-time image enhancements"""
        # Convert to PIL for enhancements
        if not PIL_AVAILABLE:
            return frame
        
        try:
            # BGR to RGB
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            pil_image = Image.fromarray(rgb_frame)
            
            # Apply enhancements
            if brightness != 1.0:
                enhancer = ImageEnhance.Brightness(pil_image)
                pil_image = enhancer.enhance(brightness)
            
            if contrast != 1.0:
                enhancer = ImageEnhance.Contrast(pil_image)
                pil_image = enhancer.enhance(contrast)
            
            if saturation != 1.0:
                enhancer = ImageEnhance.Color(pil_image)
                pil_image = enhancer.enhance(saturation)
            
            # Convert back to OpenCV format
            enhanced = np.array(pil_image)
            enhanced = cv2.cvtColor(enhanced, cv2.COLOR_RGB2BGR)
            
            return enhanced
        except Exception as e:
            print(f"Enhancement error: {e}")
            return frame
    
    def capture_headshot(self, 
                        auto_enhance: bool = True,
                        crop_to_face: bool = True) -> Optional[str]:
        """
        Capture a professional headshot
        Returns: path to saved image
        """
        if not self.camera or not self.camera.isOpened():
            print("Camera not available")
            return None
        
        ret, frame = self.camera.read()
        if not ret:
            print("Failed to capture frame")
            return None
        
        # Apply enhancements
        if auto_enhance:
            frame = self.apply_real_time_enhancements(frame, 
                                                      brightness=1.1, 
                                                      contrast=1.1,
                                                      saturation=0.95)
        
        # Crop to face if requested
        if crop_to_face:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(gray, 1.1, 5, minSize=(100, 100))
            
            if len(faces) > 0:
                # Get largest face
                face = max(faces, key=lambda f: f[2] * f[3])
                x, y, w, h = face
                
                # Add padding
                padding = int(w * 0.5)
                x1 = max(0, x - padding)
                y1 = max(0, y - padding)
                x2 = min(frame.shape[1], x + w + padding)
                y2 = min(frame.shape[0], y + h + padding)
                
                frame = frame[y1:y2, x1:x2]
        
        # Save image
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"headshot_{timestamp}.jpg"
        filepath = self.output_dir / filename
        
        cv2.imwrite(str(filepath), frame, [cv2.IMWRITE_JPEG_QUALITY, 95])
        
        print(f"✅ Headshot saved: {filepath}")
        return str(filepath)
    
    def capture_session(self, 
                       num_shots: int = 5,
                       auto_enhance: bool = True) -> list:
        """
        Capture multiple headshots in a session
        Returns: list of file paths
        """
        if not self.start_camera():
            print("❌ Failed to start camera")
            return []
        
        captured = []
        shot_count = 0
        
        print("\n📸 HEADSHOT CAPTURE SESSION")
        print("=" * 50)
        print(f"Target: {num_shots} shots")
        print("Controls:")
        print("  SPACE - Capture photo")
        print("  Q - Quit session")
        print("=" * 50)
        
        try:
            while shot_count < num_shots:
                ret, frame = self.camera.read()
                if not ret:
                    break
                
                # Apply enhancements for preview
                if auto_enhance:
                    preview = self.apply_real_time_enhancements(frame)
                else:
                    preview = frame
                
                # Add guidelines
                annotated, face_info = self.detect_face_and_guidelines(preview)
                
                # Add shot counter
                cv2.putText(annotated, f"Shots: {shot_count}/{num_shots}", 
                           (annotated.shape[1] - 200, 40),
                           cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
                
                # Show preview
                cv2.imshow('Headshot Capture', annotated)
                
                key = cv2.waitKey(1) & 0xFF
                
                if key == ord(' '):  # Space bar - capture
                    filepath = self.capture_headshot(auto_enhance, crop_to_face=True)
                    if filepath:
                        captured.append(filepath)
                        shot_count += 1
                        print(f"✅ Captured {shot_count}/{num_shots}")
                
                elif key == ord('q'):  # Q - quit
                    print("\n⏹️  Session ended early")
                    break
        
        finally:
            cv2.destroyAllWindows()
            self.stop_camera()
        
        print(f"\n✅ Session complete: {len(captured)} headshots captured")
        return captured
