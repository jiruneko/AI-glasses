from app.io.vision_mac import MacCamera
from app.io.audio_mac import MacTTS
from app.ai.llm_stub import describe_scene_stub
from app.core.policy import SpeechPolicy

def main():
    cam = MacCamera(device_index=0, width=640, height=480)
    tts = MacTTS()
    policy = SpeechPolicy(min_interval_sec=4.0)

    print("Starting... Press Ctrl+C to stop.")
    try:
        for frame in cam.frames():
            # ここが将来「画像→AI説明」に差し替わる場所
            desc = describe_scene_stub(frame)

            # 喋るべきか？
            if policy.should_speak(desc):
                print("SPEAK:", desc)
                tts.speak(desc)
            else:
                print("..", desc)

    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        cam.close()

if __name__ == "__main__":
    main()
