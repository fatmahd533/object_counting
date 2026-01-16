# this code is WITHOUT droidcam

import cv2
from ultralytics import solutions

# Open the camera (use index 1 for the second camera)
cap = cv2.VideoCapture(1)
if not cap.isOpened():
    print("Error: Could not open camera.")
    exit()

# Get video properties: width, height, and frames per second (fps)
w, h, fps = (int(cap.get(x)) for x in (cv2.CAP_PROP_FRAME_WIDTH, cv2.CAP_PROP_FRAME_HEIGHT, cv2.CAP_PROP_FPS))

# Calculate the middle of the screen for the vertical line
middle_x = w // 2  # Horizontal midpoint
line_points = [(middle_x, 0), (middle_x, h)]  # Vertical line across the middle of the screen

# Initialize the video writer to save the output video
video_writer = cv2.VideoWriter("object_counting_output.avi", cv2.VideoWriter_fourcc(*"mp4v"), fps, (w, h))

# Initialize the Object Counter with visualization options and other parameters
counter = solutions.ObjectCounter(
    show=False,  # Disable the second window
    region=line_points,  # Region of interest points (vertical line)
    model="yolov8n.pt",  # Use the correct YOLO model file (e.g., yolov8n.pt)
    line_width=2,  # Thickness of the lines and bounding boxes
    classes=[0],  # Detect only persons (class ID 0)
)

# Process video frames in a loop
while cap.isOpened():
    success, im0 = cap.read()
    if not success:
        print("Error: Could not read frame from camera.")
        break

    # Use the Object Counter to count objects in the frame and get the annotated image
    im0 = counter.count(im0)

    # Write the annotated frame to the output video
    video_writer.write(im0)

    # Display the annotated frame in a window
    cv2.imshow("Object Counting", im0)

    # Break the loop if 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release the video capture and writer objects
cap.release()
video_writer.release()

# Close all OpenCV windows
cv2.destroyAllWindows()