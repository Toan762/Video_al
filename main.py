import cv2
from ultralytics import YOLO

# Load model
model = YOLO("yolov8n.pt")

cap = cv2.VideoCapture("mvideo.mp4", cv2.CAP_FFMPEG)

# Line để đếm
line_y = 200

count = 0
roi_x1, roi_y1 = 200, 150
roi_x2, roi_y2 = 600, 450
car_count = 0
truck_count = 0
bus_count = 0
motor_count = 0



counted_ids = set()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.resize(frame, (800, 600))

    results = model.track(frame, persist=True)

    if results[0].boxes.id is not None:
        
        boxes = results[0].boxes.xyxy
        ids = results[0].boxes.id
        classes = results[0].boxes.cls

        for box, track_id, cls in zip(boxes, ids, classes):
            x1, y1, x2, y2 = map(int, box)
            # 4 góc bbox
            
                      
            track_id = int(track_id)
            label = model.names[int(cls)]

            # Lọc xe
            
            h, w, _ = frame.shape
            line_x = w // 2
            # Tính diện tích
            x1, y1, x2, y2 = map(int, box)
            area = (x2 - x1) * (y2 - y1)

            #cx = int((x1 + x2) / 2)
           #cy = int((y1 + y2) / 2)

        #if roi_x1 < cx < roi_x2 and roi_y1 < cy < roi_y2:
    # xử lý (đếm, vẽ, ...)

# Lọc
            total = car_count + truck_count + bus_count + motor_count
            cx = int((x1 + x2) / 2)
            cy = int((y1 + y2) / 2)
            if label in ["car", "truck", "bus", "motorbike"] :
                
                if cy > line_y and track_id not in counted_ids:
                    counted_ids.add(track_id)
                    if label == "car":
                        car_count += 1
                    elif label == "truck":
                        truck_count += 1
                    elif label == "bus":
                        bus_count += 1
                    elif label == "motorbike":
                        motor_count += 1

                    
        
                # Vẽ box
                
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)
                cv2.putText(frame, f"{label}-{track_id}", (x1, y1-10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,0,255), 2)
                #cx = int((x1 + x2) / 2)
                #r = int(max(x2 - x1, y2 - y1) / 2)
                #cv2.circle(frame, (cx, cy), r, (0,0,255), 2)
                # 4 góc bbox
                #cv2.circle(frame, (x1, y1), 5, (0,255,0), -1)  # góc trên trái
                #cv2.circle(frame, (x2, y1), 5, (0,255,0), -1)  # góc trên phải
                #cv2.circle(frame, (x1, y2), 5, (0,255,0), -1)  # góc dưới trái
                #cv2.circle(frame, (x2, y2), 5, (0,255,0), -1)  # góc dưới phải
                #cv2.rectangle(frame, (roi_x1, roi_y1), (roi_x2, roi_y2), (0,255,255), 2)

               
                cv2.putText(frame, f"Car: {car_count}", (20, 90),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)
                cv2.putText(frame, f"Truck: {truck_count}", (20, 120),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,0,0), 2)
                cv2.putText(frame, f"Bus: {bus_count}", (20, 150),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,0,255), 2)
                cv2.putText(frame, f"Motorbike: {motor_count}", (20, 190),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,255), 2)
                if total > 100:
                 cv2.putText(frame, "TRAFFIC JAM!", (250, 50),
                 cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0,0,255), 3)
                

           
                # Vẽ tâm
                #cv2.circle(frame, (cx, cy), 5, (0,255,0), -1)

                # Kiểm tra đi qua line
                if cy > line_y and track_id not in counted_ids:
                    count += 1
                    counted_ids.add(track_id)


    # Vẽ line
    #cv2.line(frame, (0, line_y), (frame.shape[1], line_y), (255,0,0), 2)
    #cv2.line(frame, (line_x, 0), (line_x, h), (255, 0, 0), 2)
   
   
    
  

    # Hiển thị count
    cv2.putText(frame, f"Count: {count}", (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255,0,0), 2)

    cv2.imshow("Vehicle Counting", frame)

    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()