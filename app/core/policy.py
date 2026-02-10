import time
import hashlib

class SpeechPolicy:
    """
    - 同じ内容を連発しない
    - 連続発話の最短間隔を設ける
    """
    def __init__(self, min_interval_sec: float = 4.0, dedupe_window_sec: float = 15.0):
        self.min_interval_sec = min_interval_sec
        self.dedupe_window_sec = dedupe_window_sec
        self.last_spoken_at = 0.0
        self.last_hash = None
        self.last_hash_at = 0.0

    def should_speak(self, text: str) -> bool:
        now = time.time()

        # 間隔制御
        if now - self.last_spoken_at < self.min_interval_sec:
            return False

        # 直近の重複を抑制
        h = hashlib.sha1(text.strip().encode("utf-8")).hexdigest()
        if self.last_hash == h and (now - self.last_hash_at) < self.dedupe_window_sec:
            return False

        self.last_spoken_at = now
        self.last_hash = h
        self.last_hash_at = now
        return True
