
import os
import subprocess

os.makedirs("output", exist_ok=True)

image = "output/vehicle_concept.png"
music = "output/background_music.wav"
video = "output/vehicle_short.mp4"

if not os.path.exists(image):
    raise FileNotFoundError("Vehicle image not found!")

if not os.path.exists(music):
    raise FileNotFoundError("Background music not found!")

command = [
    "ffmpeg", "-y",
    "-loop", "1",
    "-i", image,
    "-i", music,
    "-vf",
    "scale=1080:1920,zoompan=z='min(zoom+0.0008,1.12)':d=450:s=1080x1920:fps=30,format=yuv420p",
    "-t", "15",
    "-r", "30",
    "-c:v", "libx264",
    "-preset", "veryfast",
    "-c:a", "aac",
    "-b:a", "128k",
    "-shortest",
    "-pix_fmt", "yuv420p",
    video
]

subprocess.run(command, check=True)

print("SUCCESS: Vehicle video with music created!")
