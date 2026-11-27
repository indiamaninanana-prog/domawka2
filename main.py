import cv2
from PIL import Image

image_path = "6cbcff49dd33135a19f8970a48a0b6f4.jpg"
cat_face_cascade = cv2.CascadeClassifier('haarcascade_frontalcatface_extended.xml')
image = cv2.imread(image_path)
cat_face = cat_face_cascade.detectMultiScale(image)

cat = Image.open(image_path)
glasses = Image.open('foni-papik-pro-rmsx-p-kartinki-ochki-dlya-zreniya-na-prozrachnom-8-removebg-preview.png')
smile = Image.open('b378502c0de5d4655927a86f92cf97f8-removebg-preview.png')

cat = cat.convert("RGBA")
glasses = glasses.convert("RGBA")
smile = smile.convert("RGBA")

for (x, y, w, h) in cat_face:
    glasses = glasses.resize((w, int(h / 3)))
    cat.paste(glasses, (x, int(y + h / 4)), glasses)

    smile = smile.resize((int(w / 2), int(h / 4)))
    cat.paste(smile, (int(x + w / 4), int(y + h / 1.5)), smile)

cat.save("cat_with_glasses.png")
cat_with_glasses = cv2.imread("cat_with_glasses.png")
cv2.imshow("cat_with_glasses", cat_with_glasses)
cv2.waitKey()
# Конвертируем PIL Image (RGBA) в формат OpenCV (BGR) напрямую в памяти
cat_bgr = cv2.cvtColor(np.array(cat), cv2.COLOR_RGBA2BGR)

# Отображаем окно
cv2.imshow("cat_with_glasses", cat_bgr)
cv2.waitKey(0)
cv2.destroyAllWindows()