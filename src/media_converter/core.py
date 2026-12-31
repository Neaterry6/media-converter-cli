import pathlib, shutil, subprocess
PRESETS={"mp4":".mp4","webm":".webm","mp3":".mp3","wav":".wav","gif":".gif","thumbnail":".jpg"}
MEDIA_EXT={".mp4",".mov",".mkv",".webm",".avi",".mp3",".wav",".flac",".ogg",".m4a"}
def build_command(src,preset="mp4",out=None,width=None,start=None,duration=None,crf=23):
    if preset not in PRESETS: raise ValueError(f"preset must be one of {sorted(PRESETS)}")
    src=pathlib.Path(src); out=pathlib.Path(out) if out else src.with_suffix(PRESETS[preset])
    cmd=["ffmpeg","-y"]
    if start is not None: cmd+=["-ss",str(start)]
    cmd+=["-i",str(src)]
    if duration is not None: cmd+=["-t",str(duration)]
    if width: cmd+=["-vf",f"scale={width}:-2"]
    if preset=="mp4": cmd+=["-c:v","libx264","-crf",str(crf),"-c:a","aac"]
    elif preset=="webm": cmd+=["-c:v","libvpx-vp9","-crf",str(crf),"-b:v","0","-c:a","libopus"]
    elif preset=="mp3": cmd+=["-vn","-codec:a","libmp3lame","-q:a","2"]
    elif preset=="wav": cmd+=["-vn","-codec:a","pcm_s16le"]
    elif preset=="gif": cmd+=["-vf",f"fps=12,scale={width or 480}:-1:flags=lanczos"] if not width else []
    elif preset=="thumbnail": cmd+=["-frames:v","1","-q:v","2"]
    return cmd+[str(out)],out
def convert(src,preset="mp4",out_dir=None,dry_run=False,runner=subprocess.run,**kw):
    out=None
    if out_dir: out=pathlib.Path(out_dir)/(pathlib.Path(src).stem+PRESETS[preset])
    cmd,out=build_command(src,preset,out,**kw)
    if dry_run: return cmd
    if not shutil.which("ffmpeg"): raise RuntimeError("ffmpeg not found — install it: https://ffmpeg.org/download.html")
    out.parent.mkdir(parents=True,exist_ok=True)
    r=runner(cmd,capture_output=True,text=True)
    if r.returncode!=0: raise RuntimeError(r.stderr[-500:])
    return out
def batch(path,**kw):
    p=pathlib.Path(path)
    files=[p] if p.is_file() else sorted(f for f in p.iterdir() if f.suffix.lower() in MEDIA_EXT)
    return [convert(f,**kw) for f in files]
