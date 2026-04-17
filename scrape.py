import yt_dlp
import csv

channel_url = "https://www.youtube.com/@interestingbooksreviewed"
 
ydl_opts = {
        "extract_flat": True,
        "quiet": True,
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(channel_url, download=False)

with open("videos.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer = write.row(["title", "video_id", "upload_date", "duration", "url"])

    for video in info["entries"]:
        writer.writerow([
            video.get("title"),
            video.get("id"),
            video.get("duration"),
            f"https://youtube.com/watch?v={video.get('id')}",
            ])

print(f"Saved {len(info['entries'])} videos to videos.csv")

