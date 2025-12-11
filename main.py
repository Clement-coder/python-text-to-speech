from gtts import gTTS
import os

text = input("Enter text: ").strip()
if len(text) < 1:
    print("Please enter some text. Exiting.")
    exit()

filename = input("Enter output filename (default: output.mp3): ").strip()
if filename == "":
    filename = "output.mp3"
if not filename.endswith(".mp3"):
    filename += ".mp3"

try:
    tts = gTTS(text)
    tts.save(filename)
    print(f"Audio saved as {filename}")

    # Play using mpg123
    os.system(f"mpg123 {filename}")
except Exception as e:
    print("Error:", e)
