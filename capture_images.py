
import cv2
import os

# Create folders if they don't exist
os.makedirs("dataset/banana", exist_ok=True)
os.makedirs("dataset/banana_peel", exist_ok=True)

# Open webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Webcam not available")
    exit()

banana_count = len(os.listdir("dataset/banana"))
peel_count = len(os.listdir("dataset/banana_peel"))

print("Image collection started!")
print("Press B for Banana")
print("Press P for Banana Peel")
print("Press Q to quit")

while True:

    success, frame = camera.read()

    if not success:
        break

    display = frame.copy()

    cv2.putText(display, "B = Banana | P = Peel | Q = Quit",
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                0.7, (0, 255, 0), 2)

    cv2.putText(display, f"Banana: {banana_count}  Peel: {peel_count}",
                (10, 65), cv2.FONT_HERSHEY_SIMPLEX,
                0.7, (0, 255, 0), 2)

    cv2.imshow("Image Collection", display)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('b'):
        banana_count += 1
        cv2.imwrite(
            f"dataset/banana/banana_{banana_count}.jpg",
            frame
        )
        print("Banana image saved!")

    elif key == ord('p'):
        peel_count += 1
        cv2.imwrite(
            f"dataset/banana_peel/peel_{peel_count}.jpg",
            frame
        )
        print("Banana peel image saved!")

    elif key == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()

print("Image collection completed!")
print("Banana images:", banana_count)
print("Peel images:", peel_count)
