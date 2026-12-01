
import os
from PIL import Image, ImageDraw, ImageFont

# Create output folder
os.makedirs("output", exist_ok=True)

# Create a vertical YouTube Shorts image
width, height = 1080, 1920
img = Image.new("RGB", (width, height), "#080d20")
draw = ImageDraw.Draw(img)

# Background gradient
for y in range(height):
    ratio = y / height
    r = int(8 + ratio * 12)
    g = int(13 + ratio * 15)
    b = int(32 + ratio * 35)
    draw.line((0, y, width, y), fill=(r, g, b))

# Stars
for x, y in [(100,180),(850,250),(300,420),(950,600),
             (180,750),(700,180),(500,300),(900,900)]:
    draw.ellipse((x,y,x+7,y+7), fill="white")

# Road
draw.polygon(
    [(300,1250),(780,1250),(1080,1920),(0,1920)],
    fill="#171d2b"
)
draw.line((540,1300,540,1920), fill="#f5c542", width=9)

# Futuristic car body
draw.rounded_rectangle(
    (170,950,910,1270),
    radius=110,
    fill="#e52345",
    outline="#ffffff",
    width=8
)

# Car roof and windows
draw.polygon(
    [(330,970),(450,760),(700,760),(830,970)],
    fill="#a9d8f5",
    outline="white"
)
draw.line((575,770,575,960), fill="#243b55", width=12)

# Wheels
for x in [300,780]:
    draw.ellipse((x-95,1160,x+95,1350), fill="#080808")
    draw.ellipse((x-48,1207,x+48,1303), fill="#aab5c5")

# Headlights
draw.rounded_rectangle((175,1030,265,1090), radius=20, fill="#fff4a3")
draw.rounded_rectangle((815,1030,905,1090), radius=20, fill="#fff4a3")

# Text
try:
    font = ImageFont.truetype("DejaVuSans-Bold.ttf", 65)
except:
    font = ImageFont.load_default()

draw.text((100,120), "DIECAST UNBOXED", font=font, fill="white")
draw.text((100,350), "FUTURE VEHICLES", font=font, fill="#48d9ff")

# Save image
img.save("output/vehicle_concept.png")

print("SUCCESS: Vehicle image created!")
