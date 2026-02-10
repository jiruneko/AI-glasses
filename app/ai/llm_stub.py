import time

# ダミー：とりあえず動くように「時間で違う文」を返すだけ
def describe_scene_stub(frame) -> str:
    sec = int(time.time()) % 6
    candidates = [
        "前方の状況を確認しています。",
        "周囲に人がいるかもしれません。",
        "足元に注意してください。",
        "進行方向は比較的安全そうです。",
        "障害物がある可能性があります。",
        "道が開けています。",
    ]
    return candidates[sec]
