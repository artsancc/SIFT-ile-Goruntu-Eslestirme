# SIFT ile Görüntü Özellik Eşleştirme ve Görselleştirme

Bu proje, SIFT (Scale-Invariant Feature Transform) algoritmasını kullanarak iki farklı görüntü arasındaki ortak noktaları (anahtar noktaları) tespit eder ve Brute-Force Matcher kullanarak bu noktaları görsel olarak eşleştirir.

# Proje Hakkında

Bu çalışma, bilgisayar görüsünün en temel problemlerinden biri olan özellik eşleştirme üzerine odaklanmıştır. Görüntüler döndürülse veya ölçekleri değiştirilse bile SIFT algoritması sayesinde nesneler arasındaki bağ korunur.

# Kullanılan Kütüphaneler

OpenCV

Numpy

# Nasıl Çalışır?

Görüntü İşleme: 
Görüntüler renkli olarak yüklenir ancak analiz için gri tonlamaya dönüştürülür.

SIFT Özellik Çıkarımı:
Görüntüdeki ayırt edici noktalar (Keypoints) ve bu noktaların 128 boyutlu matematiksel özetleri hesaplanır.

BFMatcher (Brute-Force):
Birinci görüntüdeki her bir nokta, ikinci görüntüdeki tüm noktalarla Öklid mesafesi (L2 Norm) kullanılarak kıyaslanır.

Lowe's Ratio Test: 
Eşleşmelerin doğruluğunu kanıtlamak için en iyi aday ile ikinci en iyi aday kıyaslanır. Mesafe farkı belirgin olan noktalar doğru kabul edilir.

Boyutlandırma ve Gösterim:
Sonuç görüntüsü ekrana sığması için orantılı olarak yeniden boyutlandırılır.

#Input

![img1](https://github.com/user-attachments/assets/b04d62ff-4d98-4e46-90d3-8d950bea7892)
![img2](https://github.com/user-attachments/assets/a477d34d-408f-405e-8eae-d683ceda1883)

#Output

![sonuc](https://github.com/user-attachments/assets/4ff1066f-8c58-45a3-9495-ed3e7fd02218)

# Sonuç

Bu uygulama sonucunda elde edilen çizgiler, iki görüntü arasındaki fiziksel karşılıkları temsil eder. Lowe's Ratio Test sayesinde yanlış yere giden oklar temizlenmiş, temiz ve güvenilir bir eşleştirme görseli oluşturulmuştur.
