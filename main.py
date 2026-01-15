import cv2

# カメラをキャプチャ
cap = cv2.VideoCapture(0)

# カメラが正常に開いたか確認
if not cap.isOpened():
    print("カメラを開くことができません")
    exit()

while True:
    # フレームを読み込む
    ret, frame = cap.read()
    
    if not ret:
        print("フレームを読み込めません")
        break
    
    # フレームを表示
    cv2.imshow('Camera', frame)
    
    # 'q'キーで終了
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# リソースを解放
cap.release()
cv2.destroyAllWindows()