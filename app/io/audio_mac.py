import subprocess

class MacTTS:
    def __init__(self, voice=None, rate=None):
        self.voice = voice
        self.rate = rate

    def speak(self, text: str):
        cmd = ["say"]
        if self.voice:
            cmd += ["-v", self.voice]
        if self.rate:
            cmd += ["-r", str(self.rate)]
        cmd.append(text)
        subprocess.run(cmd, check=False)
