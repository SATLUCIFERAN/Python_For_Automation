# ======================================================================
# yt_data_miner.py
# The YouTube Data Scythe: Downloads Media and Analyzes Performance Metrics
# ======================================================================

# GLOBAL IMPORTS: Bringing the necessary tools to the workshop.
import yt_dlp                          # Media downloading engine.
from pathlib import Path                 # Robust file path handling.
from googleapiclient.discovery import build # Google API client for connection.
import pandas as pd                      # Data analysis and reporting.

# API CREDENTIALS AND CONSTANTS
# NOTE: The API key below is for demonstration only. A real key must be secured.
API_KEY = "Your_API_KEY" 
YOUTUBE_API_SERVICE_NAME = "youtube" # The specific Google service.
YOUTUBE_API_VERSION = "v3"           # The API protocol version.

# ======================================================================
# BOT STEP 1: THE MEDIA HARVESTER (yt-dlp Integration)
# ======================================================================

def download_video_or_audio(url, download_audio_only=True):
    """
    Downloads a video or extracts audio from a single YouTube URL.
    """
    
    # 1. Setup the output directory
    out_dir = Path("./downloads")
    out_dir.mkdir(exist_ok=True) 
    
    # 2. Define the Base yt-dlp Configuration
    ydl_opts = {
        'outtmpl': str(out_dir / '%(title)s.%(ext)s'), 
        'noplaylist': True, 
        'logtostderr': True, 
    }
    
    # 3. Conditional Audio Extraction (The MP3 Switch)
    if download_audio_only:
        ydl_opts.update({
            'format': 'bestaudio/best', 
            'postprocessors': [{
                # This postprocessor REQUIRES FFmpeg to be installed and in PATH.
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192', 
            }],
            'extract_audio': True, 
        })
        print(f"Attempting to extract and convert audio track from: {url}")
    else:
        print(f"Attempting to download full video from: {url}")

    # 4. Execution and ID Retrieval
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info_dict = ydl.extract_info(url, download=True) 
            # FFmpeg error occurs here if not found. If successful, ID is returned.
            return True, info_dict.get('id')
    except Exception as e:
        print(f"Error downloading {url}: {e}")
        return False, None


# ======================================================================
# BOT STEP 2: THE API ANALYST (YouTube Data API)
# ======================================================================

def fetch_video_stats(video_ids):
    """Fetches statistics (views, likes, comments) for a list of video IDs."""
    
    # Safety Check
    if not API_KEY or API_KEY == "YOUR_API_KEY":
        print("\nERROR: Please replace 'YOUR_API_KEY' with a real Google API key to fetch stats.")
        return pd.DataFrame()
        
    try:
        # 1. Build the service object: The API Gateway
        youtube = build(
            YOUTUBE_API_SERVICE_NAME, 
            YOUTUBE_API_VERSION, 
            developerKey=API_KEY 
        )

        # 2. Construct and Execute the Request
        request = youtube.videos().list(
            part="snippet,statistics", 
            id=','.join(video_ids)     
        )
        response = request.execute() 

        # 3. Processing and Flattening the Data
        stats_list = []
        for item in response.get("items", []):
            snippet = item.get("snippet", {})
            stats = item.get("statistics", {})
            
            stats_list.append({
                "Video Title": snippet.get("title", "N/A"),
                "Channel Title": snippet.get("channelTitle", "N/A"),
                "Views": int(stats.get("viewCount", 0)),
                "Likes": int(stats.get("likeCount", 0)),
                "Comments": int(stats.get("commentCount", 0)),
                "Video ID": item.get("id")
            })
            
        return pd.DataFrame(stats_list)

    except Exception as e:
        print(f"API Error fetching stats: {e}")
        return pd.DataFrame()


# ======================================================================
# MASTER EXECUTION: The Orchestrator
# ======================================================================

if __name__ == "__main__":
    
    # 1. Define the videos to process
    YOUTUBE_URLS = [
        "https://www.youtube.com/watch?v=dQw4w9WgXcQ", # Rick Astley - Never Gonna Give You Up
        # Removed the long, messy URL to avoid continuation line issues in a clean script block.
        # "https://www.youtube.com/watch?v=L2xfP8o38C8&list=RDL2xfP8o38C8&start_radio=1", 
        "https://www.youtube.com/watch?v=L2xfP8o38C8", # Example A Town with an Ocean View (Cleaned URL)
        # Add your own URLs here!
    ]
    
    video_ids_to_fetch = []
    
    # 2. Run the Download Stage
    print("--- STARTING MEDIA HARVESTER STAGE (yt-dlp) ---")
    for url in YOUTUBE_URLS:
        # success must be True to proceed.
        success, video_id = download_video_or_audio(url, download_audio_only=True) 
        if success and video_id:
            video_ids_to_fetch.append(video_id)

    # 3. Run the API Analysis Stage
    if video_ids_to_fetch:
        print("\n--- STARTING API ANALYST STAGE (YouTube Data API) ---")
        stats_df = fetch_video_stats(video_ids_to_fetch)
        
        # 4. Display the Report
        if not stats_df.empty:
            print("\n=========================================================")
            print("YouTube Video Statistics Report")
            print("=========================================================")
            print(stats_df.to_markdown(index=False)) 
            print("=========================================================")
        else:
            print("No statistics could be retrieved. Check your API Key and video IDs.")
    else:
        # This message correctly appears when FFmpeg is missing.
        print("No videos were successfully processed to fetch IDs.")