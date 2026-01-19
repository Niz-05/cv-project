import cv2

# Mở camera (0 = camera mặc định)
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Không mở được camera! Kiểm tra webcam.")
    exit()

print("Camera mở thành công! Nhấn 'q' để thoát, 's' để lưu ảnh.")

while True:
    ret, frame = cap.read()  # Đọc frame

    if not ret:
        print("Không nhận được frame. Thoát...")
        break

    cv2.imshow('Camera Thực Tế', frame)  # Hiển thị

    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):  # Nhấn 'q' để thoát
        break

    if key == ord('s'):  # Nhấn 's' để lưu ảnh
        cv2.imwrite('saved_frame.png', frame)
        print("Đã lưu ảnh: saved_frame.png")

# Giải phóng
cap.release()
cv2.destroyAllWindows()