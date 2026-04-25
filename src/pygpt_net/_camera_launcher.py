from pygpt_net.app import run
from pygpt_net.core.camera import Camera, CaptureWorker
from PySide6.QtWidgets import QApplication
from PySide6.QtCore import QTimer
import sys
import signal
import cv2
import os

class MinimalWindow:
    def __init__(self):
        self.core = self.Core()
        self.controller = self.Controller()

    class Core:
        def __init__(self):
            # Provide any necessary attributes or methods
            pass

    class Controller:
        def __init__(self):
            # Provide any necessary attributes or methods
            pass

class CameraLauncher:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.window = MinimalWindow()  # Use the minimal window
        self.camera = Camera(self.window)  # Pass the window to the Camera
        self.camera_worker = None
        self.timer = QTimer()
        self.timer.timeout.connect(self.capture_image)
        self.capture_interval = 1000  # 1 seconds in milliseconds
        self.image_dir = '../data/capture/images'
        self.image_count = 0

        # Ensure the directory exists
        os.makedirs(self.image_dir, exist_ok=True)

        # Set up signal handler for Cmd-C
        signal.signal(signal.SIGINT, self.handle_interrupt)

    def start_camera_capture(self):
        """Start the camera capture process."""
        if self.camera_worker is None:
            self.camera_worker = CaptureWorker()
            self.camera_worker.window = self  # Assuming window is needed for signals
            self.camera_worker.signals.capture.connect(self.handle_frame)
            self.camera_worker.signals.finished.connect(self.on_camera_finished)
            self.camera_worker.run()
            self.timer.start(self.capture_interval)

    def stop_camera_capture(self):
        """Stop the camera capture process."""
        if self.camera_worker is not None:
            self.camera_worker.allow_finish = True
            self.camera_worker = None
            self.timer.stop()
            print("Camera capture stopped.")

    def capture_image(self):
        """Capture an image from the camera."""
        if self.camera_worker is not None and self.camera_worker.capture is not None:
            # Read a frame from the camera
            ret, frame = self.camera_worker.capture.read()
            if ret:
                # Save the frame as an image file
                image_path = os.path.join(self.image_dir, f'image_{self.image_count:04d}.png')
                cv2.imwrite(image_path, frame)
                print(f"Image captured and saved to {image_path}")
                self.image_count += 1
            else:
                print("Failed to capture image.")

    def handle_frame(self, frame):
        """Handle the captured frame."""
        # Save the frame as an image file
        image_path = os.path.join(self.image_dir, f'image_{self.image_count:04d}.png')
        cv2.imwrite(image_path, frame)
        print(f"Frame captured and saved to {image_path}")
        self.image_count += 1

    def on_camera_finished(self):
        """Handle camera finished signal."""
        print("Camera capture finished")

    def handle_interrupt(self, signum, frame):
        """Handle interrupt signal (Cmd-C)."""
        print("Interrupt received, stopping camera capture...")
        self.stop_camera_capture()
        sys.exit(0)

    def run(self):
        """Run the application."""
        self.start_camera_capture()  # Start the camera when the app runs
        sys.exit(self.app.exec())

if __name__ == '__main__':
    launcher = CameraLauncher()
    launcher.run() 