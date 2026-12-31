import argparse, shlex
from .core import PRESETS, batch
def main(argv=None):
    ap=argparse.ArgumentParser(prog="media-convert",description="Convert your own audio/video with ffmpeg presets.")
    ap.add_argument("path",help="media file or folder"); ap.add_argument("--preset",default="mp4",choices=sorted(PRESETS))
    ap.add_argument("--out",help="output folder"); ap.add_argument("--width",type=int)
    ap.add_argument("--start"); ap.add_argument("--duration"); ap.add_argument("--crf",type=int,default=23)
    ap.add_argument("--dry-run",action="store_true")
    a=ap.parse_args(argv)
    for r in batch(a.path,preset=a.preset,out_dir=a.out,dry_run=a.dry_run,width=a.width,start=a.start,duration=a.duration,crf=a.crf):
        print(shlex.join(r) if isinstance(r,list) else r)
    return 0
if __name__=="__main__": raise SystemExit(main())
