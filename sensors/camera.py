from picamera2 import Picamera2


# Initialize camera
def init_camera(width=640, height=480):
    camera = Picamera2()

    config = camera.create_preview_configuration(
        main={
            "size": (width, height),
            "format": "RGB888"
        }
    )

    camera.configure(config)
    camera.start()

    return camera


# Capture image
def read_camera(camera):
    frame = camera.capture_array()
    return frame


# Release camera resources
def close_camera(camera):
    camera.stop()
    camera.close()