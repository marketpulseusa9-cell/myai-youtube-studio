
import os
import subprocess

os.makedirs("output", exist_ok=True)

image = "output/vehicle_concept.png"
video = "output/vehicle_short.mp4"

if not os.path.exists(image):
    raise FileNotFoundError("Vehicle image not found!")

command = [
    "ffmpeg",
    "-y",
    "-loop", "1",
    "-i", image,
    "-vf",
    "scale=1080:1920,zoompan=z='min(zoom+0.0008,1.12)':d=450:s=1080x1920:fps=30,format=yuv420p",
    "-t", "15",
    "-r", "30",
    "-c:v", "libx264",
    "-preset", "veryfast",
    "-pix_fmt", "yuv420p",
    video
]

subprocess.run(command, check=True)

print("SUCCESS: Your 15-second vehicle Short is ready!")
