from queue import Full

from sensors import camera
from vision import face_recognition


def vision_task(stop_event, door_queue):

    cam = None
    face_present = False
    absent_count = 0

    try:
        # Initialize camera
        cam = camera.init_camera()

        # Initialize AI models
        detector, recognizer = \
            face_recognition.init_face_recognition()

        # Load authorized face
        authorized_feature = \
            face_recognition.load_authorized_face(
                detector, recognizer
            )

        print("Vision process started")

        while not stop_event.is_set():

            # Capture image
            frame = camera.read_camera(cam)

            # Verify identity
            authorized, similarity = \
                face_recognition.verify_face(
                    detector,
                    recognizer,
                    frame,
                    authorized_feature
                )

            if authorized:

                absent_count = 0

                if not face_present:

                    try:
                        door_queue.put_nowait("OPEN")

                        face_present = True

                        print(
                            f"Access granted: "
                            f"{similarity:.3f}"
                        )

                    except Full:
                        print("Door queue is full")

            else:

                absent_count += 1

                if absent_count >= 3:
                    face_present = False

            stop_event.wait(0.5)

    except Exception as e:
        print(f"Vision process error: {e}")
        raise

    finally:
        if cam is not None:
            camera.close_camera(cam)

        print("Vision process stopped")