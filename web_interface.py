#!/usr/bin/env python3
"""
Web Interface for Video Avatar System
Simple browser-based UI for uploading photos, recording video/audio, and generating videos
"""

from flask import Flask, render_template, request, jsonify, send_file, redirect, url_for
from pathlib import Path
import os
import json
from datetime import datetime
import base64
import sys

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

try:
    from src.image_enhancer import ImageEnhancer
    ENHANCER_AVAILABLE = True
except ImportError:
    ENHANCER_AVAILABLE = False
    print("Warning: ImageEnhancer not available")

app = Flask(__name__)

# Configuration
BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / 'data'
OUTPUT_DIR = BASE_DIR / 'output'
FACE_IMAGES_DIR = DATA_DIR / 'face_images'
REFERENCE_VIDEOS_DIR = DATA_DIR / 'reference_videos'
VOICE_SAMPLES_DIR = DATA_DIR / 'voice_samples'

# Ensure directories exist
ENHANCED_DIR = DATA_DIR / 'enhanced'
HEADSHOTS_DIR = DATA_DIR / 'headshots'
for dir_path in [FACE_IMAGES_DIR, REFERENCE_VIDEOS_DIR, VOICE_SAMPLES_DIR, OUTPUT_DIR, ENHANCED_DIR, HEADSHOTS_DIR]:
    dir_path.mkdir(parents=True, exist_ok=True)

# Initialize enhancer
if ENHANCER_AVAILABLE:
    image_enhancer = ImageEnhancer()
else:
    image_enhancer = None

# Initialize headshot capture (optional, for CLI mode)
try:
    from src.headshot_capture import HeadshotCapture
    headshot_capture = HeadshotCapture(str(HEADSHOTS_DIR))
    HEADSHOT_AVAILABLE = True
except ImportError:
    headshot_capture = None
    HEADSHOT_AVAILABLE = False

# Practice script for recording
PRACTICE_SCRIPT = """
Hello, my name is [Your Name], and I'm excited to tell you about my background.

I have [X years] of experience in [your field], where I've specialized in [your specialty].

In my most recent role, I led a team that successfully [major achievement].

I'm particularly proud of [specific accomplishment] which resulted in [positive outcome].

What excites me most about this opportunity is [reason for interest].

I believe my experience in [key skill] combined with my passion for [relevant interest] makes me a strong candidate.

I'm a collaborative team player who values [core value], and I'm always eager to learn and grow.

Thank you for considering my application. I look forward to discussing how I can contribute to your team.
"""

@app.route('/')
def index():
    """Main dashboard"""
    # Get current status
    photos = list(FACE_IMAGES_DIR.glob('*.jpg')) + list(FACE_IMAGES_DIR.glob('*.png'))
    videos = list(REFERENCE_VIDEOS_DIR.glob('*.mp4'))
    voices = list(VOICE_SAMPLES_DIR.glob('*.wav')) + list(VOICE_SAMPLES_DIR.glob('*.mp3'))
    outputs = list(OUTPUT_DIR.glob('*.mp4'))
    
    status = {
        'has_photo': len(photos) > 0,
        'has_video': len(videos) > 0,
        'has_voice': len(voices) > 0,
        'photo_count': len(photos),
        'video_count': len(videos),
        'voice_count': len(voices),
        'output_count': len(outputs)
    }
    
    return render_template('index.html', status=status, practice_script=PRACTICE_SCRIPT)


@app.route('/upload/photo', methods=['POST'])
def upload_photo():
    """Upload reference photo"""
    if 'photo' not in request.files:
        return jsonify({'error': 'No photo provided'}), 400
    
    file = request.files['photo']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    # Save file
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f'portrait_{timestamp}.jpg'
    filepath = FACE_IMAGES_DIR / filename
    file.save(filepath)
    
    return jsonify({
        'success': True,
        'message': f'Photo uploaded successfully: {filename}',
        'filepath': str(filepath)
    })


@app.route('/upload/video', methods=['POST'])
def upload_video():
    """Upload reference video"""
    if 'video' not in request.files:
        return jsonify({'error': 'No video provided'}), 400
    
    file = request.files['video']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    # Save file
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f'reference_{timestamp}.mp4'
    filepath = REFERENCE_VIDEOS_DIR / filename
    file.save(filepath)
    
    return jsonify({
        'success': True,
        'message': f'Video uploaded successfully: {filename}',
        'filepath': str(filepath)
    })


@app.route('/upload/voice', methods=['POST'])
def upload_voice():
    """Upload voice recording"""
    if 'voice' not in request.files:
        return jsonify({'error': 'No voice recording provided'}), 400
    
    file = request.files['voice']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    # Save file
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f'voice_{timestamp}.wav'
    filepath = VOICE_SAMPLES_DIR / filename
    file.save(filepath)
    
    return jsonify({
        'success': True,
        'message': f'Voice uploaded successfully: {filename}',
        'filepath': str(filepath)
    })


@app.route('/photo/<filename>')
def view_photo(filename):
    """View uploaded photo (for preview)"""
    try:
        file_path = FACE_IMAGES_DIR / filename
        if file_path.exists():
            # Determine mimetype from extension
            mimetype = 'image/jpeg'
            if filename.lower().endswith('.png'):
                mimetype = 'image/png'
            return send_file(str(file_path), mimetype=mimetype)
        return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/status')
def get_status():
    """Get current system status"""
    photos = list(FACE_IMAGES_DIR.glob('*.jpg')) + list(FACE_IMAGES_DIR.glob('*.png'))
    videos = list(REFERENCE_VIDEOS_DIR.glob('*.mp4'))
    voices = list(VOICE_SAMPLES_DIR.glob('*.wav')) + list(VOICE_SAMPLES_DIR.glob('*.mp3'))
    outputs = list(OUTPUT_DIR.glob('*.mp4'))
    
    return jsonify({
        'photos': [f.name for f in photos],
        'videos': [f.name for f in videos],
        'voices': [f.name for f in voices],
        'outputs': [f.name for f in outputs],
        'ready_to_generate': len(photos) > 0 or len(videos) > 0
    })


@app.route('/script')
def get_script():
    """Get practice script for recording"""
    # Try to load the full professional script
    try:
        script_file = Path('PROFESSIONAL_SCRIPT.md')
        if script_file.exists():
            with open(script_file, 'r', encoding='utf-8') as f:
                full_script = f.read()
        else:
            full_script = PRACTICE_SCRIPT
    except Exception as e:
        full_script = PRACTICE_SCRIPT
    
    return jsonify({
        'script': full_script,
        'duration_estimate': '5 minutes',
        'tips': [
            'Speak naturally and at a comfortable pace',
            'Look directly at the camera',
            'Use natural hand gestures',
            'Smile and show enthusiasm',
            'Take pauses between sections',
            'Maintain good posture',
            'Read from the teleprompter naturally'
        ]
    })


@app.route('/generate', methods=['POST'])
def generate_video():
    """Generate avatar video"""
    data = request.json
    script_text = data.get('script', '')
    
    if not script_text:
        return jsonify({'error': 'No script provided'}), 400
    
    # Save script to file
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    script_file = OUTPUT_DIR / f'script_{timestamp}.txt'
    with open(script_file, 'w') as f:
        f.write(script_text)
    
    # Get reference image/video
    photos = list(FACE_IMAGES_DIR.glob('*.jpg')) + list(FACE_IMAGES_DIR.glob('*.png'))
    videos = list(REFERENCE_VIDEOS_DIR.glob('*.mp4'))
    
    if not photos and not videos:
        return jsonify({'error': 'No reference photo or video found. Please upload one first.'}), 400
    
    # Prepare generation command
    output_file = OUTPUT_DIR / f'video_{timestamp}.mp4'
    
    if photos:
        reference = str(photos[0])
        method = 'sadtalker'
        ref_type = 'image'
    else:
        reference = str(videos[0])
        method = 'wav2lip'
        ref_type = 'video'
    
    # Note: Actual generation would call the generate_video.py script
    # For now, return the command that would be run
    
    return jsonify({
        'success': True,
        'message': 'Video generation queued',
        'command': f'python scripts/generate_video.py --script {script_file} --reference-{ref_type} {reference} --output {output_file} --method {method}',
        'output_path': str(output_file),
        'note': 'Run this command in terminal to generate the video'
    })

@app.route('/generate/avatar', methods=['POST'])
def generate_avatar_video():
    """Generate avatar video with custom script and lip-sync"""
    try:
        data = request.json
        script_text = data.get('script', '')
        
        if not script_text:
            return jsonify({'error': 'No script provided', 'success': False}), 400
        
        # Get generation options
        voice_engine = data.get('voice_engine', 'gtts')
        language = data.get('language', 'en')
        speed = data.get('speed', 1.0)
        lipsync_model = data.get('lipsync_model', 'wav2lip')
        add_bg_music = data.get('add_background_music', False)
        bg_music = data.get('background_music', 'corporate')
        music_volume = data.get('music_volume', 20)
        
        # Save script to file
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        script_file = OUTPUT_DIR / f'script_{timestamp}.txt'
        with open(script_file, 'w', encoding='utf-8') as f:
            f.write(script_text)
        
        # Get reference image/video
        photos = list(FACE_IMAGES_DIR.glob('*.jpg')) + list(FACE_IMAGES_DIR.glob('*.png'))
        videos = list(REFERENCE_VIDEOS_DIR.glob('*.mp4'))
        
        if not photos and not videos:
            return jsonify({
                'error': 'No reference photo or video found. Please upload one in the Upload tab first.',
                'success': False
            }), 400
        
        # Prepare generation parameters
        output_file = OUTPUT_DIR / f'avatar_{timestamp}.mp4'
        audio_file = OUTPUT_DIR / f'audio_{timestamp}.mp3'
        
        if photos:
            reference = str(photos[0])
            ref_type = 'image'
        else:
            reference = str(videos[0])
            ref_type = 'video'
        
        # Build generation command with all options
        cmd_parts = [
            'python scripts/generate_video.py',
            f'--script "{script_file}"',
            f'--reference-{ref_type} "{reference}"',
            f'--output "{output_file}"',
            f'--method {lipsync_model}',
            f'--voice-engine {voice_engine}',
            f'--language {language}',
            f'--speed {speed}'
        ]
        
        if add_bg_music:
            cmd_parts.append(f'--background-music {bg_music}')
            cmd_parts.append(f'--music-volume {music_volume}')
        
        command = ' '.join(cmd_parts)
        
        # Save job info
        job_file = OUTPUT_DIR / f'job_{timestamp}.json'
        job_info = {
            'job_id': timestamp,
            'script': script_text,
            'reference': reference,
            'ref_type': ref_type,
            'voice_engine': voice_engine,
            'language': language,
            'speed': speed,
            'lipsync_model': lipsync_model,
            'output_file': str(output_file),
            'audio_file': str(audio_file),
            'status': 'queued',
            'created_at': datetime.now().isoformat(),
            'command': command
        }
        
        with open(job_file, 'w') as f:
            json.dump(job_info, f, indent=2)
        
        return jsonify({
            'success': True,
            'message': 'Avatar video generation queued',
            'job_id': timestamp,
            'command': command,
            'output_path': str(output_file),
            'note': 'Run the command in terminal to generate the video with accurate lip-sync'
        })
        
    except Exception as e:
        return jsonify({'error': str(e), 'success': False}), 500

@app.route('/generate/status/<job_id>')
def get_generation_status(job_id):
    """Get status of video generation job"""
    try:
        job_file = OUTPUT_DIR / f'job_{job_id}.json'
        
        if not job_file.exists():
            return jsonify({'error': 'Job not found', 'success': False}), 404
        
        with open(job_file, 'r') as f:
            job_info = json.load(f)
        
        # Check if output file exists
        output_file = Path(job_info['output_file'])
        if output_file.exists():
            job_info['status'] = 'complete'
            job_info['completed_at'] = datetime.now().isoformat()
            
            # Update job file
            with open(job_file, 'w') as f:
                json.dump(job_info, f, indent=2)
        
        return jsonify({
            'success': True,
            'job_id': job_id,
            'status': job_info.get('status', 'unknown'),
            'filename': output_file.name if output_file.exists() else None,
            'created_at': job_info.get('created_at'),
            'completed_at': job_info.get('completed_at')
        })
        
    except Exception as e:
        return jsonify({'error': str(e), 'success': False}), 500

@app.route('/recordings/list')
def list_recordings():
    """List all recorded videos on the server"""
    try:
        recordings = []
        
        # Check video uploads folder
        video_dir = REFERENCE_VIDEOS_DIR
        if video_dir.exists():
            for video_file in video_dir.glob('*'):
                if video_file.is_file() and video_file.suffix.lower() in ['.mp4', '.webm', '.avi', '.mov']:
                    stat = video_file.stat()
                    recordings.append({
                        'filename': video_file.name,
                        'path': str(video_file.relative_to(BASE_DIR)),
                        'size': stat.st_size,
                        'size_mb': round(stat.st_size / (1024 * 1024), 2),
                        'modified': datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M:%S'),
                        'type': 'video'
                    })
        
        # Check output folder for generated videos
        if OUTPUT_DIR.exists():
            for video_file in OUTPUT_DIR.glob('*'):
                if video_file.is_file() and video_file.suffix.lower() in ['.mp4', '.webm', '.avi', '.mov']:
                    stat = video_file.stat()
                    recordings.append({
                        'filename': video_file.name,
                        'path': str(video_file.relative_to(BASE_DIR)),
                        'size': stat.st_size,
                        'size_mb': round(stat.st_size / (1024 * 1024), 2),
                        'modified': datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M:%S'),
                        'type': 'generated'
                    })
        
        # Sort by modified time (newest first)
        recordings.sort(key=lambda x: x['modified'], reverse=True)
        
        return jsonify({'recordings': recordings, 'count': len(recordings)})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/recordings/delete/<path:filename>', methods=['DELETE', 'POST'])
def delete_recording(filename):
    """Delete a recording"""
    try:
        # Security: only allow deletion from safe directories
        safe_dirs = [REFERENCE_VIDEOS_DIR, OUTPUT_DIR]
        file_path = None
        
        for safe_dir in safe_dirs:
            potential_path = safe_dir / filename
            if potential_path.exists() and potential_path.is_file():
                # Verify it's actually in the safe directory (prevent path traversal)
                try:
                    potential_path.resolve().relative_to(safe_dir.resolve())
                    file_path = potential_path
                    break
                except ValueError:
                    continue
        
        if file_path and file_path.exists():
            file_path.unlink()
            return jsonify({'message': f'Deleted {filename}', 'success': True})
        else:
            return jsonify({'error': 'File not found', 'success': False}), 404
            
    except Exception as e:
        return jsonify({'error': str(e), 'success': False}), 500

@app.route('/recordings/download/<path:filename>')
def download_recording(filename):
    """Download a recording"""
    try:
        safe_dirs = [REFERENCE_VIDEOS_DIR, OUTPUT_DIR]
        
        for safe_dir in safe_dirs:
            potential_path = safe_dir / filename
            if potential_path.exists() and potential_path.is_file():
                # Verify it's actually in the safe directory
                try:
                    potential_path.resolve().relative_to(safe_dir.resolve())
                    return send_file(
                        str(potential_path),
                        as_attachment=True,
                        download_name=filename
                    )
                except ValueError:
                    continue
        
        return jsonify({'error': 'File not found'}), 404
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/recordings/rename', methods=['POST'])
def rename_recording():
    """Rename a recording"""
    try:
        data = request.get_json()
        old_filename = data.get('old_filename')
        new_filename = data.get('new_filename')
        
        if not old_filename or not new_filename:
            return jsonify({'error': 'Missing filename', 'success': False}), 400
        
        safe_dirs = [REFERENCE_VIDEOS_DIR, OUTPUT_DIR]
        
        for safe_dir in safe_dirs:
            old_path = safe_dir / old_filename
            if old_path.exists() and old_path.is_file():
                # Verify it's in safe directory
                try:
                    old_path.resolve().relative_to(safe_dir.resolve())
                    new_path = safe_dir / new_filename
                    old_path.rename(new_path)
                    return jsonify({
                        'message': f'Renamed to {new_filename}',
                        'success': True,
                        'new_filename': new_filename
                    })
                except ValueError:
                    continue
        
        return jsonify({'error': 'File not found', 'success': False}), 404
            
    except Exception as e:
        return jsonify({'error': str(e), 'success': False}), 500

@app.route('/enhance/image', methods=['POST'])
def enhance_image():
    """Enhance an uploaded image"""
    try:
        if not ENHANCER_AVAILABLE:
            return jsonify({'error': 'Image enhancement not available', 'success': False}), 500
        
        # Handle both JSON and form data
        if request.is_json:
            data = request.get_json()
        else:
            # Form data with file upload
            data = json.loads(request.form.get('data', '{}'))
        
        filename = data.get('filename')
        operation = data.get('operation', 'enhance')
        
        if not filename:
            return jsonify({'error': 'No filename provided', 'success': False}), 400
        
        # Find file in multiple possible directories
        input_path = None
        for directory in [FACE_IMAGES_DIR, HEADSHOTS_DIR, ENHANCED_DIR]:
            potential_path = directory / filename
            if potential_path.exists():
                input_path = potential_path
                break
        
        if not input_path:
            return jsonify({'error': f'File not found: {filename}', 'success': False}), 404
        
        output_filename = f"{Path(filename).stem}_enhanced{Path(filename).suffix}"
        output_path = ENHANCED_DIR / output_filename
        
        # Apply enhancement based on operation
        if operation == 'enhance':
            result = image_enhancer.enhance_image_quality(
                str(input_path),
                str(output_path),
                brightness=float(data.get('brightness', 1.1)),
                contrast=float(data.get('contrast', 1.1)),
                sharpness=float(data.get('sharpness', 1.2)),
                color=float(data.get('color', 1.0))
            )
        elif operation == 'upscale':
            result = image_enhancer.upscale_image(
                str(input_path),
                str(output_path),
                scale_factor=int(data.get('scale', 2))
            )
        elif operation == 'remove_bg':
            result = image_enhancer.remove_background(
                str(input_path),
                str(output_path)
            )
        elif operation == 'face_crop':
            result = image_enhancer.detect_and_crop_face(
                str(input_path),
                str(output_path)
            )
        elif operation == 'style':
            result = image_enhancer.apply_style_transfer(
                str(input_path),
                data.get('style', 'professional'),
                str(output_path)
            )
        elif operation == 'replace_bg':
            bg_type = data.get('bg_type', 'color')
            feather = int(data.get('feather', 5))
            
            if bg_type == 'blur':
                result = image_enhancer.change_background(
                    str(input_path),
                    '',
                    str(output_path),
                    blur_background=True
                )
            elif bg_type == 'color':
                bg_color = data.get('bg_color', '#FFFFFF')
                app.logger.info(f"Replacing background with color: {bg_color}, feather: {feather}")
                app.logger.info(f"Input: {input_path}, Output: {output_path}")
                result = image_enhancer.replace_background_natural(
                    str(input_path),
                    bg_color,
                    str(output_path),
                    feather_amount=feather
                )
                app.logger.info(f"Background replacement complete: {result}")
            elif bg_type == 'image':
                # Handle background image from form data
                if 'background' in request.files:
                    bg_file = request.files['background']
                    bg_path = TEMP_DIR / f"bg_{bg_file.filename}"
                    bg_file.save(str(bg_path))
                    result = image_enhancer.replace_background_natural(
                        str(input_path),
                        str(bg_path),
                        str(output_path),
                        feather_amount=feather
                    )
                    bg_path.unlink(missing_ok=True)
                else:
                    return jsonify({'error': 'Background image required', 'success': False}), 400
        elif operation == 'change_color':
            target_color = data.get('target_color', '#000080')
            color_shift = float(data.get('color_shift', 0.3))
            result = image_enhancer.change_clothing_color(
                str(input_path),
                str(output_path),
                target_color=target_color,
                color_shift=color_shift
            )
        else:
            return jsonify({'error': 'Unknown operation', 'success': False}), 400
        
        return jsonify({
            'success': True,
            'message': f'Image enhanced: {operation}',
            'filename': output_filename,
            'path': str(output_path)
        })
        
    except Exception as e:
        return jsonify({'error': str(e), 'success': False}), 500

@app.route('/enhance/list')
def list_enhanced():
    """List enhanced images"""
    try:
        enhanced_images = []
        
        if ENHANCED_DIR.exists():
            for img_file in ENHANCED_DIR.glob('*'):
                if img_file.is_file() and img_file.suffix.lower() in ['.jpg', '.jpeg', '.png', '.webp']:
                    stat = img_file.stat()
                    enhanced_images.append({
                        'filename': img_file.name,
                        'size': stat.st_size,
                        'size_mb': round(stat.st_size / (1024 * 1024), 2),
                        'modified': datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
                    })
        
        enhanced_images.sort(key=lambda x: x['modified'], reverse=True)
        
        return jsonify({'images': enhanced_images, 'count': len(enhanced_images)})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/enhance/image/<filename>')
def view_enhanced(filename):
    """View enhanced image (for preview)"""
    try:
        file_path = ENHANCED_DIR / filename
        if file_path.exists():
            # Determine mimetype from extension
            mimetype = 'image/jpeg'
            if filename.lower().endswith('.png'):
                mimetype = 'image/png'
            return send_file(str(file_path), mimetype=mimetype)
        return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/enhance/download/<filename>')
def download_enhanced(filename):
    """Download enhanced image"""
    try:
        file_path = ENHANCED_DIR / filename
        if file_path.exists():
            return send_file(str(file_path), as_attachment=True, download_name=filename)
        return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/headshot/capture', methods=['POST'])
def capture_headshot():
    """Capture headshot from webcam stream"""
    try:
        data = request.json
        image_data = data.get('image')
        
        if not image_data:
            return jsonify({'error': 'No image data provided', 'success': False}), 400
        
        # Decode base64 image
        import base64
        import io
        from PIL import Image
        
        # Remove data URL prefix if present
        if ',' in image_data:
            image_data = image_data.split(',')[1]
        
        image_bytes = base64.b64decode(image_data)
        image = Image.open(io.BytesIO(image_bytes))
        
        # Save original
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'headshot_{timestamp}.jpg'
        filepath = HEADSHOTS_DIR / filename
        image.save(str(filepath), 'JPEG', quality=95)
        
        # Optionally auto-enhance
        auto_enhance = data.get('auto_enhance', True)
        if auto_enhance and ENHANCER_AVAILABLE:
            enhanced_path = image_enhancer.enhance_image_quality(
                str(filepath),
                brightness=1.1,
                contrast=1.1,
                sharpness=1.2,
                color=0.95
            )
            
            # Optionally crop to face
            crop_face = data.get('crop_face', True)
            if crop_face:
                enhanced_path = image_enhancer.detect_and_crop_face(enhanced_path)
            
            # Copy to face_images for use in avatar
            final_filename = f'headshot_{timestamp}_enhanced.jpg'
            final_path = FACE_IMAGES_DIR / final_filename
            
            import shutil
            shutil.copy(enhanced_path, final_path)
            
            return jsonify({
                'success': True,
                'message': 'Headshot captured and enhanced',
                'filename': final_filename,
                'original': filename,
                'enhanced': Path(enhanced_path).name,
                'path': str(final_path)
            })
        else:
            # Copy to face_images
            final_path = FACE_IMAGES_DIR / filename
            import shutil
            shutil.copy(filepath, final_path)
            
            return jsonify({
                'success': True,
                'message': 'Headshot captured',
                'filename': filename,
                'path': str(final_path)
            })
        
    except Exception as e:
        return jsonify({'error': str(e), 'success': False}), 500

@app.route('/headshot/list')
def list_headshots():
    """List all captured headshots"""
    try:
        headshots = []
        
        for img_file in HEADSHOTS_DIR.glob('*'):
            if img_file.is_file() and img_file.suffix.lower() in ['.jpg', '.jpeg', '.png']:
                stat = img_file.stat()
                headshots.append({
                    'filename': img_file.name,
                    'size': stat.st_size,
                    'size_mb': round(stat.st_size / (1024 * 1024), 2),
                    'modified': datetime.fromtimestamp(stat.st_mtime).strftime('%Y-%m-%d %H:%M:%S')
                })
        
        headshots.sort(key=lambda x: x['modified'], reverse=True)
        
        return jsonify({'headshots': headshots, 'count': len(headshots)})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/headshot/image/<filename>')
def view_headshot(filename):
    """View headshot image (for preview)"""
    try:
        file_path = HEADSHOTS_DIR / filename
        if file_path.exists():
            return send_file(str(file_path), mimetype='image/jpeg')
        return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/headshot/download/<filename>')
def download_headshot(filename):
    """Download headshot"""
    try:
        file_path = HEADSHOTS_DIR / filename
        if file_path.exists():
            return send_file(str(file_path), as_attachment=True, download_name=filename)
        return jsonify({'error': 'File not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/headshot/delete/<filename>', methods=['DELETE'])
def delete_headshot(filename):
    """Delete a headshot"""
    try:
        file_path = HEADSHOTS_DIR / filename
        if file_path.exists():
            file_path.unlink()
            return jsonify({'success': True, 'message': f'Deleted {filename}'})
        return jsonify({'error': 'File not found', 'success': False}), 404
    except Exception as e:
        return jsonify({'error': str(e), 'success': False}), 500


# ===============================================================
# VOICE CLONING ROUTES
# ===============================================================

# Initialize voice cloner
try:
    from src.voice_cloner import VoiceCloner, EmotionController
    voice_cloner = VoiceCloner(data_dir=DATA_DIR)
    VOICE_CLONER_AVAILABLE = True
except Exception as e:
    print(f"Warning: Voice cloner not available: {e}")
    voice_cloner = None
    VOICE_CLONER_AVAILABLE = False

VOICES_DIR = DATA_DIR / 'voices'
VOICES_DIR.mkdir(parents=True, exist_ok=True)

@app.route('/voice/list', methods=['GET'])
def list_voices():
    """List all trained voices"""
    if not VOICE_CLONER_AVAILABLE:
        return jsonify({'voices': [], 'error': 'Voice cloner not available'})
    
    try:
        voices = voice_cloner.list_voices()
        return jsonify({'voices': voices, 'success': True})
    except Exception as e:
        return jsonify({'voices': [], 'error': str(e)}), 500

@app.route('/voice/emotions', methods=['GET'])
def get_emotions():
    """Get list of available emotions"""
    if not VOICE_CLONER_AVAILABLE:
        return jsonify({'emotions': []})
    
    emotions = EmotionController.get_emotion_list()
    return jsonify({'emotions': emotions, 'success': True})

@app.route('/voice/upload', methods=['POST'])
def upload_voice_sample():
    """Upload audio sample for voice training"""
    try:
        if 'audio' not in request.files:
            return jsonify({'error': 'No audio file provided'}), 400
        
        audio_file = request.files['audio']
        voice_name = request.form.get('voice_name', 'untitled_voice')
        
        # Create temp directory for this voice
        voice_id = voice_name.lower().replace(' ', '_')
        temp_dir = DATA_DIR / 'temp_voice_uploads' / voice_id
        temp_dir.mkdir(parents=True, exist_ok=True)
        
        # Save file
        filename = f"sample_{datetime.now().strftime('%Y%m%d_%H%M%S')}.wav"
        file_path = temp_dir / filename
        audio_file.save(str(file_path))
        
        # Get duration
        try:
            import wave
            with wave.open(str(file_path), 'r') as wf:
                frames = wf.getnframes()
                rate = wf.getframerate()
                duration = frames / float(rate)
        except:
            duration = 0
        
        return jsonify({
            'success': True,
            'filename': filename,
            'duration': round(duration, 2),
            'voice_id': voice_id
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/voice/record', methods=['POST'])
def save_voice_recording():
    """Save voice recording from browser"""
    try:
        data = request.json
        audio_data = data.get('audio')
        voice_name = data.get('voice_name', 'untitled_voice')
        
        if not audio_data:
            return jsonify({'error': 'No audio data provided'}), 400
        
        # Decode base64 audio
        audio_bytes = base64.b64decode(audio_data.split(',')[1])
        
        # Create temp directory
        voice_id = voice_name.lower().replace(' ', '_')
        temp_dir = DATA_DIR / 'temp_voice_uploads' / voice_id
        temp_dir.mkdir(parents=True, exist_ok=True)
        
        # Save file
        filename = f"recording_{datetime.now().strftime('%Y%m%d_%H%M%S')}.wav"
        file_path = temp_dir / filename
        with open(file_path, 'wb') as f:
            f.write(audio_bytes)
        
        return jsonify({
            'success': True,
            'filename': filename,
            'voice_id': voice_id
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/voice/train', methods=['POST'])
def train_voice():
    """Train a custom voice model"""
    if not VOICE_CLONER_AVAILABLE:
        return jsonify({'error': 'Voice cloner not available'}), 500
    
    try:
        data = request.json
        voice_name = data.get('voice_name')
        voice_id = data.get('voice_id')
        description = data.get('description', '')
        
        if not voice_name or not voice_id:
            return jsonify({'error': 'Voice name and ID required'}), 400
        
        # Get uploaded audio files
        temp_dir = DATA_DIR / 'temp_voice_uploads' / voice_id
        if not temp_dir.exists():
            return jsonify({'error': 'No audio samples found'}), 400
        
        audio_files = list(temp_dir.glob('*.wav')) + list(temp_dir.glob('*.mp3'))
        if len(audio_files) == 0:
            return jsonify({'error': 'No audio files found'}), 400
        
        # Train voice
        metadata = voice_cloner.train_voice(voice_name, audio_files, description)
        
        # Cleanup temp directory
        import shutil
        shutil.rmtree(temp_dir)
        
        return jsonify({
            'success': True,
            'message': f'Voice "{voice_name}" trained successfully',
            'metadata': metadata
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/voice/delete/<voice_id>', methods=['DELETE'])
def delete_voice(voice_id):
    """Delete a trained voice"""
    if not VOICE_CLONER_AVAILABLE:
        return jsonify({'error': 'Voice cloner not available'}), 500
    
    try:
        success = voice_cloner.delete_voice(voice_id)
        if success:
            return jsonify({'success': True, 'message': f'Voice deleted'})
        return jsonify({'error': 'Voice not found'}), 404
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/voice/preview', methods=['POST'])
def preview_voice():
    """Generate preview audio with a voice"""
    if not VOICE_CLONER_AVAILABLE:
        return jsonify({'error': 'Voice cloner not available'}), 500
    
    try:
        data = request.json
        voice_id = data.get('voice_id')
        text = data.get('text', 'Hello, this is a preview of my voice.')
        emotion = data.get('emotion', 'neutral')
        
        if not voice_id:
            return jsonify({'error': 'Voice ID required'}), 400
        
        # Generate audio
        output_path = DATA_DIR / 'temp' / f'preview_{voice_id}_{datetime.now().strftime("%Y%m%d_%H%M%S")}.wav'
        output_path.parent.mkdir(parents=True, exist_ok=True)
        
        voice_cloner.synthesize(
            text=text,
            output_path=str(output_path),
            voice_id=voice_id,
            emotion=emotion
        )
        
        # Return audio file
        return send_file(str(output_path), mimetype='audio/wav')
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    print("=" * 70)
    print("🎬 VIDEO AVATAR WEB INTERFACE")
    print("=" * 70)
    print()
    print("Starting web server...")
    print("Open your browser to: http://localhost:5000")
    print()
    print("Press Ctrl+C to stop the server")
    print("=" * 70)
    
    # Try port 8080 if 5000 is blocked
    app.run(debug=True, host='0.0.0.0', port=8080)
