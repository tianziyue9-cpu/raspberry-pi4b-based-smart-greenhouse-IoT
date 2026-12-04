import cv2
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

DETECTION_MODEL = BASE_DIR / "models" / \
    "face_detection_yunet_2023mar.onnx"

RECOGNITION_MODEL = BASE_DIR / "models" / \
    "face_recognition_sface_2021dec.onnx"

AUTHORIZED_FACE = BASE_DIR / "data" / \
    "authorized_face.jpg"

MATCH_THRESHOLD = 0.5


# Initialize face detection and recognition
def init_face_recognition():

    detector = cv2.FaceDetectorYN.create(
        str(DETECTION_MODEL),
        "",
        (640, 480),
        0.9,
        0.3,
        5000
    )

    recognizer = cv2.FaceRecognizerSF.create(
        str(RECOGNITION_MODEL),
        ""
    )

    return detector, recognizer


# Extract facial features
def extract_feature(detector, recognizer, frame):

    height, width = frame.shape[:2]

    detector.setInputSize((width, height))

    _, faces = detector.detect(frame)

    if faces is None or len(faces) != 1:
        return None

    aligned_face = recognizer.alignCrop(
        frame, faces[0]
    )

    feature = recognizer.feature(aligned_face)

    return feature.copy()


# Load authorized face
def load_authorized_face(detector, recognizer):

    image = cv2.imread(str(AUTHORIZED_FACE))

    if image is None:
        raise ValueError("Authorized face image not found")

    feature = extract_feature(
        detector, recognizer, image
    )

    if feature is None:
        raise ValueError("Expected exactly one face")

    return feature


# Verify identity
def verify_face(detector, recognizer,
                frame, authorized_feature):

    current_feature = extract_feature(
        detector, recognizer, frame
    )

    if current_feature is None:
        return False, None

    similarity = recognizer.match(
        authorized_feature,
        current_feature,
        cv2.FaceRecognizerSF_FR_COSINE
    )

    authorized = similarity >= MATCH_THRESHOLD

    return authorized, float(similarity)