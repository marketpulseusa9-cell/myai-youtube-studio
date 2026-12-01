
import math
import wave
import struct
import os

os.makedirs("output", exist_ok=True)

sample_rate = 44100
duration = 15
volume = 0.16

notes = [110, 138.59, 164.81, 220]
frames = []

for i in range(sample_rate * duration):
    t = i / sample_rate
    note = notes[int(t / 3.75) % len(notes)]

    fade = min(1, t / 1.5, (duration - t) / 1.5)
    sound = (
        math.sin(2 * math.pi * note * t) * 0.55
        + math.sin(2 * math.pi * note * 2 * t) * 0.20
        + math.sin(2 * math.pi * note * 0.5 * t) * 0.15
    )

    sample = int(32767 * volume * fade * sound)
    frames.append(struct.pack("<h", sample))

with wave.open("output/background_music.wav", "wb") as audio:
    audio.setnchannels(1)
    audio.setsampwidth(2)
    audio.setframerate(sample_rate)
    audio.writeframes(b"".join(frames))

print("SUCCESS: Original background music created!")
  
