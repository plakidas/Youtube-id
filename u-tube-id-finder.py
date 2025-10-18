import requests
import re

def get_channel_id_from_video(url):
    # Get HTML content of the YouTube video page
    response = requests.get(url)
    html = response.text

    # Find channelId in the page source
    match = re.search(r'"channelId":"(UC[0-9A-Za-z_-]{22})"', html)
    if match:
        return match.group(1)
    else:
        return None

# Example usage
video_url = "https://www.youtube.com/watch?v=vcvJRM05SGc"  # replace with your video link
channel_id = get_channel_id_from_video(video_url)

if channel_id:
    print(f"✅ Channel ID: {channel_id}")
else:
    print("❌ Channel ID not found.")
