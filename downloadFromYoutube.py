import yt_dlp

url = 'https://www.youtube.com/live/c1K4Vs_5G64'

# First, let's see what formats are available
ydl_opts = {
    'outtmpl': 'downloads/%(title)s.%(ext)s',
    'format': 'bestvideo+bestaudio/best'
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])