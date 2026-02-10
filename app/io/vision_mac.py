import cv2

class MacCamera:
    def __init__(self, device_index=0, width=640, height=480):
        self.cap = cv2.VideoCapture(device_index)
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)

        if not self.cap.isOpened():
            raise RuntimeError("Camera not available. Check permissions or device index.")

    def frames(self):
        while True:
            ok, frame = self.cap.read()
            if not ok:
                continue
            yield frame

    def close(self):
        if self.cap:
            self.cap.release()
