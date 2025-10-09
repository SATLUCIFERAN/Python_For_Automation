import os
from moviepy import VideoFileClip, AudioFileClip

def create_final_video(source_video_file, audio_alert_file, output_filename="final_output.mp4"):
    """
    Assembles a custom video file by trimming a source video to the length
    of a narration audio file and replacing the original soundtrack.

    Requires FFmpeg (installed automatically by moviepy) to handle encoding.
    """
    print(f"--- Starting assembly of {output_filename} ---")
    
    try:
        # 1. Loading the Digital Canvas and Audio Layer
        video_clip = VideoFileClip(source_video_file)
        audio_clip = AudioFileClip(audio_alert_file)
        
        print(f"Loaded Video: {video_clip.duration:.2f}s | Loaded Audio: {audio_clip.duration:.2f}s")

        # 2. Mastering Time: The Cut and Splice Ritual
        # (MoviePy 2.x) use .subclipped and trim safely to the shorter duration
        end_time = min(video_clip.duration, audio_clip.duration)
        final_video_clip = video_clip.subclipped(0, end_time)
        print(f"Video trimmed to {end_time:.2f}s to match narration window")

        # 3. The Narrative Layer: Audio-Video Fusion
        # (MoviePy 2.x) use .with_audio
        final_video_clip = final_video_clip.with_audio(audio_clip)

        # 4. The Final Render: Encoding the Masterpiece
        print("Rendering final video artifact... (FFmpeg working)")
        final_video_clip.write_videofile(
            output_filename, 
            codec="libx264",
            audio_codec="aac",
            temp_audiofile='temp-audio.m4a',
            remove_temp=True
            # If your source lacks FPS (e.g., image clip), add: fps=24
        )
        print(f"\n[SUCCESS] Final artifact saved: {output_filename}")
        
    except Exception as e:
        print(f"\n[ERROR] An error occurred during video processing: {e}")
        print("Ensure FFmpeg is correctly installed/linked and input files are valid.")

if __name__ == "__main__":
    # --- EXECUTION BLOCK ---
    # NOTE: You MUST have a video file named 'source.mp4' and the 'alert.mp3' 
    # file (created in Section 34.2.1) in your project folder to run this code.
    
    # 1. Define the input assets
    SOURCE_VIDEO = "source.mp4" 
    NARRATION_AUDIO = "alert.mp3"
    
    # 2. Check if the necessary files exist before starting
    if not os.path.exists(SOURCE_VIDEO):
        print(f"ERROR: Source video '{SOURCE_VIDEO}' not found.")
        print("Please place a video file named 'source.mp4' in the same directory.")
    elif not os.path.exists(NARRATION_AUDIO):
        print(f"ERROR: Audio narration '{NARRATION_AUDIO}' not found.")
        print("Run the script from Section 34.2.1 first to create the narration file.")
    else:
        # 3. Execute the creation process
        print("--- Initiating Video Assembly Protocol ---")
        create_final_video(SOURCE_VIDEO, NARRATION_AUDIO)
