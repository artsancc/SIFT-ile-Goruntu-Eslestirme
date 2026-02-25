import cv2

# Görüntüleri oku
img1 = cv2.imread("img1.jpg", 1)
img2 = cv2.imread("img2.jpg", 1)

# SIFT nesnesini başlat
sift = cv2.SIFT_create()

# Keypoints ve Descriptors bul
kp1, des1 = sift.detectAndCompute(img1, None)
kp2, des2 = sift.detectAndCompute(img2, None)

# BFMatcher Nesnesini Oluştur
bf = cv2.BFMatcher(cv2.NORM_L2, crossCheck=False)

# k-En Yakın Komşu eşleşmesini gerçekleştir (k=2)
matches = bf.knnMatch(des1, des2, k=2)


# En iyi eşleşmeyi, ikinci en iyiyle kıyaslayarak hataları ayıklarız.
good_matches = []
for m, n in matches:
    if m.distance < 0.7 * n.distance:
        good_matches.append(m)

# Eşleşmeleri Görselleştir (İlk 20 en iyi eşleşme)
result_img = cv2.drawMatches(
    img1, kp1,
    img2, kp2,
    good_matches[:20],
    None,
    flags=cv2.DrawMatchesFlags_NOT_DRAW_SINGLE_POINTS
)

# Boyutlandır
scale = 0.6
width = int(result_img.shape[1] * scale)
height = int(result_img.shape[0] * scale)
resized_res = cv2.resize(result_img, (width, height), interpolation=cv2.INTER_AREA)

# Sonuc
cv2.imshow("sonuc", resized_res)
cv2.imwrite("sonuc.jpg", resized_res)
cv2.waitKey(0)
cv2.destroyAllWindows()