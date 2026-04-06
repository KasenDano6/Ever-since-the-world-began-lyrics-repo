import time 
from threading import Thread, Lock
import sys
import argparse
from typing import List, Tuple

lock = Lock()

def animate_text(text, delay=0.1):
    with lock:
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()

def sing_lyric(lyric, delay, speed):
    time.sleep(delay)
    animate_text(lyric, speed)

def sing_song():
    # Format: (Lyric Text, Start Delay in seconds, Character Typing Speed)
    # Timings are calibrated to the dramatic ballad tempo of the original song.
    lyrics = [
        ("\nAnd we're another piece of the puzzle", 0.0, 0.09),
        ("Just another part of the plan", 4.0, 0.10),
        ("How one life touches the other", 8.0, 0.11),
        ("Is so hard to understand", 12.0, 0.14),
        ("Still we walk this road together", 16.5, 0.11),
        ("We travel through as far as we can", 20.5, 0.11),
        ("And we have waited for this moment in time", 25.0, 0.10),
        ("Ever since the world began...", 30.0, 0.15),
         ("Lyrics made by Kasen.", 35.0, 0.15),
    ]

    threads = []
    # Unpacking all three variables directly from the lyrics list
    for lyric, delay, speed in lyrics:
        t = Thread(target=sing_lyric, args=(lyric, delay, speed))
        threads.append(t)

    for t in threads:
        t.start()

    for t in threads:
        t.join()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Animate lyrics text.")
    parser.add_argument("--file", "-f", help="Path to lyrics file. Each line can be: text || delay || speed", default=None)
    args = parser.parse_args()

    if args.file:
        def load_lyrics(path: str) -> Tuple[List[str], List[float], List[float]]:
            lines = []
            delays = []
            speeds = []
            with open(path, encoding='utf-8') as fh:
                for ln in fh:
                    ln = ln.strip()
                    if not ln:
                        continue
                    parts = [p.strip() for p in ln.split('||')]
                    text = parts[0]
                    delay = float(parts[1]) if len(parts) > 1 and parts[1] else 0.0
                    speed = float(parts[2]) if len(parts) > 2 and parts[2] else 0.05
                    lines.append(text)
                    delays.append(delay)
                    speeds.append(speed)
            return lines, delays, speeds

        file_lyrics, file_delays, file_speeds = load_lyrics(args.file)
        threads = []
        for i in range(len(file_lyrics)):
            t = Thread(target=sing_lyric, args=(file_lyrics[i], file_delays[i], file_speeds[i]))
            threads.append(t)
            
        for t in threads:
            t.start()
            
        for t in threads:
            t.join()
    else:
        sing_song()