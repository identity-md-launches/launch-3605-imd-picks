"""Assemble the 73.6 s IMD PICKS master from scratch media and SVG graphics.

This is the edit decision list. Run from repository root after sourcing the
original generated action footage, live-site captures and narration listed in
README.md, then run generate_frames.py. No website interface is reconstructed.
"""

from __future__ import annotations

import subprocess
import shutil
from pathlib import Path

SCR = Path("test/scratch")
PART = SCR / "mainparts"
PART.mkdir(parents=True, exist_ok=True)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-r", "30", "-movflags", "+faststart", "-an"]


def run(args):
    print("ENCODE", args[-1], flush=True)
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *map(str, args)], check=True)


parts = []


def add(path):
    parts.append(path)


def sport(key, offset, frames, title=None):
    dest = PART / f"{len(parts):02d}-{key}.mp4"
    text = ""
    if title:
        title_file = SCR / f"title-{len(parts):02d}.txt"
        title_file.write_text(title)
        text = (f",drawbox=x=0:y=750:w=iw:h=260:color=0x06121e@0.50:t=fill"
                f",drawbox=x=106:y=803:w=120:h=7:color=0x39e0ad:t=fill"
                f",drawtext=fontfile={FONT}:textfile={title_file}:fontsize=83:fontcolor=white:x=105:y=842")
    vf = ("crop=1920:1080:0:4,eq=contrast=1.08:saturation=1.12:brightness=-0.025,"
          "drawbox=x=0:y=0:w=iw:h=55:color=black@1:t=fill,"
          "drawbox=x=0:y=1025:w=iw:h=55:color=black@1:t=fill" + text)
    run(["-ss", str(offset), "-i", SCR / f"{key}.mp4", "-vf", vf, "-frames:v", str(frames), *ENC, dest])
    add(dest)


def still(key, frames):
    dest = PART / f"{len(parts):02d}-{key}.mp4"
    # The source is a real 1440 × 900 browser capture at device scale factor 2.
    crop_y = 120 if key == "selected-full" else 0
    vf = f"scale=1920:1200,crop=1920:1080:0:{crop_y}"
    if key == "selected-full":
        # Editorial focus ring around the actual request control in the capture.
        vf += ",drawbox=x=1400:y=922:w=430:h=72:color=0x39e0ad@0.8:t=3"
    focus_x = 0.72 if key == "selected-full" else 0.5
    vf += (f",zoompan=z='min(zoom+0.0004,1.05)':d=1:"
           f"x='(iw-iw/zoom)*{focus_x}':y='(ih-ih/zoom)*0.5':"
           "s=1920x1080:fps=30,format=yuv420p")
    run(["-loop", "1", "-framerate", "30", "-i", Path("sources/site") / f"{key}.jpg", "-vf", vf,
         "-frames:v", str(frames), *ENC, dest])
    add(dest)


def graphic(key):
    dest = PART / f"{len(parts):02d}-{key}.mp4"
    shutil.copyfile(SCR / f"{key}.mp4", dest)
    add(dest)


def main():
    for key, offset, title in [
        ("ufc", .25, "EVERY FIGHT."),
        ("hockey", .85, "EVERY GAME."),
        ("volleyball", 1.15, "EVERY SAVE."),
        ("soccer", 1.05, "EVERY MOMENT."),
        ("tennis", 1.30, "EVERY DECISION."),
        ("football", 1.00, "BEYOND THE ODDS.")]:
        sport(key, offset, 45, title)

    graphic("swarm")
    still("home-full", 75)
    still("connect-full", 60)
    still("sports-full", 90)
    still("selected-full", 105)
    graphic("pricing")
    graphic("report")

    for key, offset in [
        ("ufc", 2.45), ("hockey", 2.25), ("volleyball", 2.45),
        ("soccer", 2.35), ("tennis", 2.50), ("football", 2.40),
        ("soccer", 3.25), ("tennis", 3.15), ("hockey", 3.30),
        ("volleyball", 3.30), ("ufc", 3.25), ("football", 3.35)]:
        sport(key, offset, 29)
    graphic("endcard")

    playlist = SCR / "playlist.txt"
    playlist.write_text("".join(f"file 'mainparts/{p.name}'\n" for p in parts))
    run(["-f", "concat", "-safe", "0", "-i", playlist, "-c", "copy", SCR / "main-visual.mp4"])

    # Timings are based on the rendered voice takes, accelerated 10% for a
    # 73.6 s master. The score remains underneath a lightly limited voice mix.
    starts = [0.6, 9.3, 24.0, 35.0, 45.3, 58.2]
    filters = ["[1:a]atrim=0:73.6,asetpts=PTS-STARTPTS,volume=0.23,afade=t=in:st=0:d=0.6,afade=t=out:st=71.4:d=2.2[m]"]
    for i, t in enumerate(starts, 2):
        delay = round(t*1000)
        filters.append(f"[{i}:a]atempo=1.10,volume=1.25,adelay={delay}|{delay}[v{i-1}]")
    filters.append("[8:a]atrim=0:9,asetpts=PTS-STARTPTS,volume=0.20,afade=t=out:st=8:d=1[s1]")
    filters.append("[8:a]atrim=9:20,asetpts=PTS-STARTPTS,volume=0.20,adelay=58000|58000,afade=t=out:st=68:d=1[s2]")
    filters.append("[m][v1][v2][v3][v4][v5][v6][s1][s2]amix=inputs=9:duration=first:dropout_transition=0,alimiter=limit=0.95[a]")
    run(["-i", SCR / "main-visual.mp4", "-i", SCR / "music.mp3",
         *sum((["-i", SCR / f"vo{i}.mp3"] for i in range(1, 7)), []),
         "-i", SCR / "sfx.mp3",
         "-filter_complex", ";".join(filters), "-map", "0:v:0", "-map", "[a]",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2",
         "-movflags", "+faststart", "-t", "73.6", SCR / "main-mixed.mp4"])
    run(["-i", SCR / "main-mixed.mp4", "-map", "0:v:0", "-map", "0:a:0",
         "-c:v", "copy", "-af", "loudnorm=I=-18:LRA=9:TP=-2.5", "-c:a", "aac",
         "-b:a", "192k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart",
         "artifacts/video.mp4"])


if __name__ == "__main__":
    main()
