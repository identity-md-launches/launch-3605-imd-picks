"""Assemble portrait social cut and teaser from genuine assets and original graphics."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

SCR = Path("test/scratch")
PART = SCR / "socialparts"
PART.mkdir(parents=True, exist_ok=True)
Path("promo").mkdir(exist_ok=True)
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-r", "30", "-movflags", "+faststart", "-an"]


def run(args):
    print("ENCODE", args[-1], flush=True)
    subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *map(str, args)], check=True)


def sport(key, offset, frames, x, name):
    dest=PART/f"{name}.mp4"
    vf=f"crop=612:1088:{x}:0,scale=1080:1920,eq=contrast=1.06:saturation=1.12:brightness=-0.02,format=yuv420p"
    run(["-ss",str(offset),"-i",SCR/f"{key}.mp4","-vf",vf,"-frames:v",str(frames),*ENC,dest])
    return dest


def site(key, frames, vf, name):
    dest=PART/f"{name}.mp4"
    run(["-loop","1","-framerate","30","-i",Path("sources/site")/f"{key}.jpg", "-vf",vf,
         "-frames:v",str(frames),*ENC,dest])
    return dest


def graphic(key, name, frames=None):
    src=SCR/f"vertical-{key}.mp4"
    dest=PART/f"{name}.mp4"
    if frames is None:
        shutil.copyfile(src,dest)
    else:
        run(["-i",src,"-frames:v",str(frames),*ENC,dest])
    return dest


def concat(paths, target):
    pl=SCR/f"{target}-playlist.txt"
    pl.write_text("".join(f"file 'socialparts/{p.name}'\n" for p in paths))
    run(["-f","concat","-safe","0","-i",pl,"-c","copy",SCR/f"{target}-visual.mp4"])


def mix(target, voice, duration, voice_delay):
    delay=round(voice_delay*1000)
    fc=(f"[1:a]atrim=0:{duration},asetpts=PTS-STARTPTS,volume=0.25,"
        f"afade=t=out:st={duration-2}:d=2[m];"
        f"[2:a]volume=1.25,adelay={delay}|{delay}[v];"
        f"[3:a]atrim=0:5,asetpts=PTS-STARTPTS,volume=0.17,afade=t=out:st=4:d=1[s];"
        "[m][v][s]amix=inputs=3:duration=first:dropout_transition=0,alimiter=limit=0.95[a]")
    raw=SCR/f"{target}-mixed.mp4"
    run(["-i",SCR/f"{target}-visual.mp4","-i",SCR/"music.mp3","-i",SCR/f"vo-{voice}.mp3",
         "-i",SCR/"sfx.mp3","-filter_complex",fc,"-map","0:v:0","-map","[a]",
         "-c:v","copy","-c:a","aac","-b:a","192k","-ar","48000","-ac","2",
         "-movflags","+faststart","-t",str(duration),raw])
    normalized=SCR/f"{target}-normalized.mp4"
    run(["-i",raw,"-map","0:v:0","-map","0:a:0","-c:v","copy",
         "-af","loudnorm=I=-18:LRA=9:TP=-2.5","-c:a","aac","-b:a","192k",
         "-ar","48000","-ac","2","-movflags","+faststart",
         normalized])
    run(["-i",normalized,"-t",str(duration),"-map","0:v:0","-map","0:a:0",
         "-c:v","libx264","-preset","slow","-crf","31","-pix_fmt","yuv420p",
         "-c:a","aac","-b:a","96k","-movflags","+faststart",
         Path("promo")/f"{target}.mp4"])


def main():
    crops={"ufc":610,"hockey":1050,"volleyball":840,"soccer":420,"tennis":990,"football":500}
    keys=["ufc","hockey","volleyball","soccer","tennis","football"]
    opening=[sport(k,1.3,25,crops[k],f"open-{i:02d}-{k}") for i,k in enumerate(keys)]
    swarm=graphic("swarm","swarm-vertical",60)
    home=site("home-full",60,
              "crop=1100:1450:0:0,scale=1080:1424,pad=1080:1920:0:248:color=0x07121e,"
              "drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='OPEN IMD PICKS':fontsize=53:fontcolor=0x39e0ad:x=78:y=90,"
              "drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='LIVE WEBSITE  •  IMDPICKS.COM':fontsize=29:fontcolor=white:x=78:y=1780",
              "site-home")
    selected=site("selected-full",60,
                  "crop=800:1600:1980:100,scale=900:1800,pad=1080:1920:90:60:color=0x07121e",
                  "site-selected")
    pricing=graphic("pricing","pricing-vertical",90)
    report=graphic("report","report-full")
    last=[sport("soccer",2.55,60,crops["soccer"],"last-soccer"),
          sport("football",2.55,60,crops["football"],"last-football")]
    end=PART/"endcard-extended.mp4"
    run(["-stream_loop","1","-i",SCR/"vertical-endcard.mp4","-t","7",*ENC,end])
    concat([*opening,swarm,home,selected,report,pricing,*last,end],"vertical-30s")
    mix("vertical-30s","vertical",30,.4)

    swarm_short=graphic("swarm","swarm-short",120)
    pricing_short=graphic("pricing","pricing-short",60)
    teaser_end=graphic("endcard","endcard-teaser")
    concat([*opening,swarm_short,pricing_short,teaser_end],"teaser-15s")
    mix("teaser-15s","teaser",15,.3)


if __name__=="__main__":
    main()
