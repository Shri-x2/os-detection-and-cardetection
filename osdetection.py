import cv2
import mediapipe as mp
print(dir(mp.solutions.pose))
mp_pose = mp.solutions.pose
pose = mp_pose.Pose()
mpdraw = mp.solutions.drawing_utils
cam = cv2.VideoCapture(0)
while cam.isOpened():
    ret, frame = cam.read()
    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    data = pose.process(rgb)
    if data.pose_landmarks:
        mpdraw.draw_landmarks(frame, data.pose_landmarks, mp_pose.POSE_CONNECTIONS)
    cv2.imshow("pose detection using mediapipe", frame)
    if cv2.waitKey(1) == 27:
        break
cam.release()
cv2.destroyAllWindows()

