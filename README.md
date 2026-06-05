## Smart Vision

Smart Vision is a small, local Python project for real-time object detection with spoken alerts. It uses a YOLOv8 model to detect objects from a webcam, estimates relative distance from bounding-box area, determines left/center/right direction, and announces detections using text-to-speech.

**Quick summary**: runs live camera detection, draws boxes and labels on the feed, and speaks brief messages like "person is Close on Left".

**Requirements**
- Python 3.8+
- ultralytics
- opencv-python
- pyttsx3

Install dependencies (recommended inside a virtual environment):

```
python -m venv venv
venv\Scripts\activate   # Windows
pip install -r requirements.txt
```

If you prefer a one-off install:

```
pip install ultralytics opencv-python pyttsx3
```

**Usage**
- Start the app with: `python main.py`
- The script opens your default camera (index 0). Press `Esc` to quit.

**Files**
- [main.py](main.py): Application entrypoint — captures frames, runs detection, annotates frames, and triggers speech alerts.
- [detector.py](detector.py): Loads the YOLO model (`yolov8n.pt`) and runs inference.
- [distance.py](distance.py): Simple heuristic that maps bounding-box area to `Far`, `Close`, or `Very Close`.
- [direction.py](direction.py): Computes `Left`, `Right`, or `front of you` based on object center.
- [voice.py](voice.py): Wraps `pyttsx3` to speak detection messages.
- [alerts.py](alerts.py): (empty) placeholder for future alert logic.
- [test.py](test.py): Tiny interactive test harness for `voice.speak()`.
- `yolov8n.pt`: The YOLOv8 model file used by `detector.py` (kept in project root).

**Notes & tips**
- `requirements.txt` contains the packages used by the project. If you see encoding issues, convert it to UTF-8.
- If the camera doesn't open, try changing the index in `cv2.VideoCapture(0)`.
- On some Windows systems `pyttsx3` voices require additional packages; consult `pyttsx3` docs if speech fails.

**Next steps / ideas**
- Add a configuration file for camera index, cooldown, and model path.
- Implement `alerts.py` (logging, notifications, custom rules).
- Replace the simple distance heuristic with a calibrated depth estimator.

If you want, I can: update `requirements.txt` to UTF-8, add a small CLI, or commit these changes. Which would you like next?
