# 📁 Recording Management Guide

## Overview
The **Manage Recordings** tab provides a comprehensive interface to view, organize, download, and delete all your video recordings stored on the server.

---

## 🎯 Features

### 1. View All Recordings
- **Server-side recordings**: All videos uploaded or recorded are listed
- **Generated videos**: Avatar videos created by the system
- **Automatic organization**: Sorted by date (newest first)

### 2. Recording Information
Each recording displays:
- 📝 **Filename**: Full name of the video file
- 📏 **File size**: Size in megabytes (MB)
- 📅 **Date modified**: When the file was last updated
- 🏷️ **Type badge**: 
  - **Recorded** (blue) = Uploaded or recorded videos
  - **Generated** (purple) = AI-generated avatar videos

---

## 🛠️ Actions Available

### ▶️ Play
**What it does**: Opens the video in a full-screen modal player

**How to use**:
1. Click the **"▶️ Play"** button on any recording
2. Video opens in modal with playback controls
3. Use controls to:
   - Play/Pause
   - Adjust volume
   - Seek through video
   - Go fullscreen (browser dependent)
4. Click the red **✕** or outside the modal to close

**Benefits**:
- ✅ Quick preview without downloading
- ✅ Verify video quality and content
- ✅ Check recordings before using in generation

---

### ⬇️ Download
**What it does**: Downloads the video file to your computer

**How to use**:
1. Click the **"⬇️ Download"** button
2. Browser prompts for download location
3. File saves with original filename

**Use cases**:
- Backup important recordings
- Share videos externally
- Edit in external video software
- Archive completed projects

---

### ✏️ Rename
**What it does**: Changes the filename of the recording

**How to use**:
1. Click the **"✏️ Rename"** button
2. Popup shows current filename
3. Type new filename (keep the file extension!)
4. Click OK to confirm
5. Page refreshes to show new name

**Tips**:
- ✅ Use descriptive names: `interview_take1.mp4`
- ✅ Include dates: `avatar_2024_12_01.webm`
- ✅ Organize by project: `project_alpha_final.mp4`
- ⚠️ Keep the file extension (.mp4, .webm, etc.)

**Example**:
- Old: `recording.webm`
- New: `john_interview_professional.webm`

---

### 🗑️ Delete
**What it does**: Permanently removes the recording from the server

**How to use**:
1. Click the **"🗑️ Delete"** button
2. Confirmation dialog appears
3. Review the filename carefully
4. Click **OK** to confirm deletion
5. File is removed and list updates

**⚠️ Important Warnings**:
- **Cannot be undone**: Deleted files are permanently removed
- **No trash/recycle bin**: File is immediately deleted
- **Download first**: Consider downloading important files before deleting
- **Double-check**: Make sure you're deleting the correct file

**When to delete**:
- Test recordings no longer needed
- Failed or corrupt videos
- Duplicate recordings
- Free up server storage space
- Remove outdated versions

---

## 📋 Recording Types

### Recorded Videos (Blue Badge)
**Location**: `data/reference_videos/`

**What they are**:
- Videos you uploaded via Upload tab
- Videos you recorded via Record tab
- Reference videos for avatar generation

**Uses**:
- Source material for Wav2Lip (video-based generation)
- Reference for facial movements and expressions
- Training data for voice cloning

---

### Generated Videos (Purple Badge)
**Location**: `output/`

**What they are**:
- AI-generated avatar videos
- Created using your script and reference materials
- Final output from video generation process

**Uses**:
- Final deliverable videos
- Job interview submissions
- Video application materials
- Professional presentations

---

## 🔄 Refresh List

**Button**: **"🔄 Refresh List"**

**When to use**:
- After uploading new videos
- After generating new avatars
- If list seems out of date
- After deleting files

**How it works**:
- Queries server for current file list
- Updates display with latest recordings
- Shows current file sizes and dates

---

## 💡 Best Practices

### Organization
1. **Use meaningful names**: `interview_final_v2.mp4` not `video123.mp4`
2. **Date your files**: `2024_12_01_presentation.mp4`
3. **Version control**: `script_v1.mp4`, `script_v2.mp4`, `script_final.mp4`
4. **Project-based**: `company_name_application.mp4`

### Storage Management
1. **Delete test recordings**: Remove practice runs and tests
2. **Archive important files**: Download final versions to your computer
3. **Regular cleanup**: Review and delete old files monthly
4. **Monitor space**: Keep an eye on total storage used

### Workflow
1. **Record multiple takes**: Don't be afraid to record several versions
2. **Review before generating**: Play recordings to verify quality
3. **Keep best versions**: Delete unsuccessful attempts
4. **Download finals**: Always save completed avatars to your computer

---

## 🎬 Complete Workflow Example

### Recording Session
1. **Record** multiple video takes in Record tab
2. Switch to **Manage Recordings** tab
3. **Play** each recording to review
4. **Rename** the best takes with descriptive names
5. **Delete** failed or poor quality recordings

### Before Generation
1. Go to **Manage Recordings**
2. **Verify** you have quality reference videos
3. **Check file sizes** (ensure not corrupted)
4. **Confirm** correct files are present

### After Generation
1. Generated video appears in **Manage Recordings**
2. **Play** to review quality
3. **Download** successful videos
4. **Rename** with project-specific name
5. **Delete** unsuccessful generations

---

## 🔍 Troubleshooting

### "No Recordings Yet"
**Problem**: Empty list message appears

**Solutions**:
- Upload or record a video first
- Click "Refresh List" button
- Check that files uploaded successfully
- Verify server is running

---

### Cannot Play Video
**Problem**: Video won't play in modal

**Solutions**:
- Check browser supports WebM/MP4 format
- Try downloading and playing locally
- Verify file isn't corrupted (check file size)
- Try a different browser (Chrome, Firefox, Edge)

---

### Delete Doesn't Work
**Problem**: File still appears after deletion

**Solutions**:
- Click "Refresh List" button
- Check browser console for errors (F12)
- Verify you have write permissions
- Try closing and reopening the tab

---

### Cannot Download
**Problem**: Download button does nothing

**Solutions**:
- Check browser popup blocker settings
- Try right-click and "Save As"
- Verify file exists (refresh list)
- Check browser download settings

---

### Rename Fails
**Problem**: Rename doesn't save new name

**Solutions**:
- Ensure you kept the file extension (.mp4, .webm)
- Don't use special characters (/, \, :, *, ?, ", <, >, |)
- Check filename isn't already in use
- Use only letters, numbers, underscores, hyphens

---

## 🔐 Security Features

### Path Traversal Protection
- Only files in safe directories accessible
- Cannot access system files outside project
- Filenames validated before operations

### Confirmation Dialogs
- Delete requires explicit confirmation
- Clear warning about permanent deletion
- Filename displayed for verification

### Access Control
- Only project video directories accessible
- No access to configuration or system files
- Safe directory restrictions enforced

---

## 📊 Storage Locations

### Reference Videos
**Path**: `data/reference_videos/`
**Contents**: 
- Uploaded videos
- Recorded videos
- Reference material

### Generated Videos
**Path**: `output/`
**Contents**:
- AI-generated avatars
- Processed videos
- Final outputs

### File Types Supported
- `.mp4` - MP4 video
- `.webm` - WebM video
- `.avi` - AVI video
- `.mov` - QuickTime video

---

## 🚀 Future Enhancements (Potential)

- 📊 Storage usage statistics
- 🎞️ Video preview thumbnails
- 📦 Batch operations (delete multiple)
- 🏷️ Custom tagging system
- 🔍 Search and filter
- 📂 Folder organization
- ✂️ Basic video trimming
- 🔄 Format conversion
- ☁️ Cloud backup integration
- 📤 Direct sharing links

---

## Need Help?

If you encounter issues:
1. Click **"Refresh List"** first
2. Check browser console (F12)
3. Verify server is running at http://127.0.0.1:8080
4. Try a different browser
5. Restart the web server if needed

**Remember**: Always download important videos before deleting them! 🎬
