import cv2
import sys

def main():
    video = cv2.VideoCapture(0)
    if not video.isOpened():
        print("Error: Could not open webcam.")
        sys.exit()

    ok, frame = video.read()
    if not ok:
        sys.exit()

    def init_my_tracker(img):
        new_tracker = cv2.TrackerCSRT_create()
        bbox = cv2.selectROI("Eyego AI Tracker", img, fromCenter=False, showCrosshair=True)
        new_tracker.init(img, bbox)
        return new_tracker, bbox

    tracker, bbox = init_my_tracker(frame)
    print("Controls: 'q' to Quit, 'r' to Re-select object")

    while True:
        ok, frame = video.read()
        if not ok: break

        timer = cv2.getTickCount()
        success, bbox = tracker.update(frame)
        fps = cv2.getTickFrequency() / (cv2.getTickCount() - timer)

        if success:
            p1 = (int(bbox[0]), int(bbox[1]))
            p2 = (int(bbox[0] + bbox[2]), int(bbox[1] + bbox[3]))
            cv2.rectangle(frame, p1, p2, (0, 255, 0), 2, 1)
            cv2.putText(frame, "Status: Tracking", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        else:
            cv2.putText(frame, "Status: Lost (Press 'r' to re-select)", (20, 50), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        cv2.putText(frame, f"FPS : {int(fps)}", (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.imshow("Eyego AI Tracker", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'): break
        elif key == ord('r'): tracker, bbox = init_my_tracker(frame)

    video.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()