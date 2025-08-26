import cv2
import pytesseract
from moviepy.editor import VideoFileClip, concatenate_videoclips

# Optional: Set Tesseract path manually
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

KEYWORDS = ["1", "4", "6", "OUT"]
FRAME_SCAN_INTERVAL = 1  # seconds
CLIP_BEFORE = 10  # seconds before keyword frame
CLIP_DURATION = 20 # total seconds per highlight

def detect_event_timestamps(video_path):
    print("🔍 Detecting highlight events...")
    cap = cv2.VideoCapture(video_path)
    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    duration = int(total_frames / fps)
    
    timestamps = []
    prev_run = 0
    prev_wicket = 0
    for sec in range(100, 5400 , FRAME_SCAN_INTERVAL):
        cap.set(cv2.CAP_PROP_POS_MSEC, sec * 1000)
        success, frame = cap.read()
        if not success:
            continue
        
        # Crop top region (score overlay usually appears here)
        height, width = frame.shape[:2]

        # Define margins
        top = int(height * 0.89)
        bottom = int(height * 0.95)
        left = int(width * 0.17)
        right = int(width * 0.235)

        # Crop the region
        cropped = frame[top:bottom, left:right]
        # cv2.rectangle(frame, (left, top), (right, bottom), (0, 255, 0), 2)
        # cv2.imshow("Cropped Area", frame)
        # cv2.waitKey(0)
        # cv2.destroyAllWindows()

        # cropped = frame[top_margin:bottom_margin, left_margin:right_margin]
        text = pytesseract.image_to_string(cropped).upper()
        number = text.strip()
        try:
            if "/" in number:
                run, wicket = number.split("/")
                if int(run) - prev_run >= 4:
                    print(f"Found '{text.strip()}' at {sec}s")
                    timestamps.append(sec)
                    prev_run = int(run)
                if int(wicket) - prev_wicket >= 1:
                    print(f"Found '{text.strip()}' at {sec}s")
                    timestamps.append(sec)
                    prev_wicket = int(wicket)
        except:
            pass


    cap.release()
    return sorted(list(set(timestamps)))

def build_clips(video_path, timestamps):
    print("✂️ Extracting highlight clips...")
    video = VideoFileClip(video_path)
    clips = []

    for ts in timestamps:
        start = max(0, ts - CLIP_BEFORE)
        end = min(video.duration, start + CLIP_DURATION)
        print(f"⏱️  Clip from {start}s to {end}s")
        clip = video.subclip(start, end)
        clips.append(clip)
    
    return clips

def save_highlights(clips, output_path="t20_highlights.mp4"):
    if not clips:
        print("⚠️ No highlights found.")
        return
    final = concatenate_videoclips(clips)
    print("💾 Saving highlight video...")
    final.write_videofile(output_path, codec="libx264", fps=24)
    print(f"🎉 Done! Highlights saved as {output_path}")

def main():
    video_path = "match_video.mp4"
    timestamps = detect_event_timestamps(video_path)
    clips = build_clips(video_path, timestamps)
    save_highlights(clips)

if __name__ == "__main__":
    main()
