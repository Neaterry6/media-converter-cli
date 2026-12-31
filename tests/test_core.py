import unittest
from media_converter.core import build_command, convert
class T(unittest.TestCase):
    def test_mp4(self):
        cmd,out=build_command("clip.mov","mp4",width=720)
        self.assertEqual(str(out),"clip.mp4"); self.assertIn("libx264",cmd); self.assertIn("scale=720:-2",cmd)
    def test_mp3_trim(self):
        cmd,out=build_command("song.wav","mp3",start="0:10",duration="30")
        self.assertIn("-vn",cmd); self.assertEqual(cmd[cmd.index("-ss")+1],"0:10")
    def test_dry_run(self):
        cmd=convert("a.mkv","webm",dry_run=True); self.assertIn("libvpx-vp9",cmd)
    def test_bad_preset(self):
        with self.assertRaises(ValueError): build_command("a.mp4","avi2")
if __name__=="__main__": unittest.main()
