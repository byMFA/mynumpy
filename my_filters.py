from my_numpy import MyNumpy #kendi yazdığım numpy sınıfnı burada importluyorum
    
class MyFilters:
    def __init__(self):
        self.my_np = MyNumpy()  
    
    #Abi mean mantığı şu tek tek pikselleri ele alıyoruz ve ele aldığımız piksellerin etrafındaki pikselleri (uzaklıgı biz seçi-
    #yoruz) toplayıp ortalamasını alıyoruz 
    #BU mean da padding yapmadık kenarlar resimden kopmasın diye direkt iptal ettik dış pikselleri ki bence bu şekilde
    #daha güzel sonuç veriyor

    def my_mean_filter(self, gorsel):
        """Kendi yazdığım mean (ortalama) filtresi"""
        satir = len(gorsel)
        sutun = len(gorsel[0])
        
        for i in range(0,satir):
            for j in range(0,sutun):
                toplam = 0
                islem_sayisi = 0
                for a in range(i-4, i+5):
                    for b in range(j-4, j+5):
                        if(0 <= a < satir and 0 <= b < sutun):
                            toplam += gorsel[a][b]
                            islem_sayisi += 1
                son_deger = toplam / islem_sayisi
                gorsel[i][j] = son_deger
        
        return gorsel
    





    
    def my_median_filter(self, gorsel):
        """Kendi yazdığım median filtresi"""
        satir = len(gorsel)
        sutun = len(gorsel[0])
        
        for i in range(satir):
            for j in range(sutun):
                degerler = []
                
                for a in range(i-7, i+8):
                    for b in range(j-7, j+8):
                        if(0 <= a < satir and 0 <= b < sutun):
                            degerler.append(gorsel[a][b])
                
                degerler.sort()
                median_deger = degerler[len(degerler) // 2]
                gorsel[i][j] = median_deger
        
        return gorsel
    




    
    def my_gaussian_filter(self, gorsel):  
        """Kendi yazdığım Gaussian filtresi (padding ile)"""
        satir = len(gorsel)
        sutun = len(gorsel[0])
        
        # 5x5 Gaussian kernel (ağırlıklar)
        gaussian_kernel = [
            [1, 10, 45, 120, 210, 252, 210, 120, 45, 10, 1],
            [10, 100, 450, 1200, 2100, 2520, 2100, 1200, 450, 100, 10],
            [45, 450, 2025, 5400, 9450, 11340, 9450, 5400, 2025, 450, 45],
            [120, 1200, 5400, 14400, 25200, 30240, 25200, 14400, 5400, 1200, 120],
            [210, 2100, 9450, 25200, 44100, 52920, 44100, 25200, 9450, 2100, 210],
            [252, 2520, 11340, 30240, 52920, 63504, 52920, 30240, 11340, 2520, 252],
            [210, 2100, 9450, 25200, 44100, 52920, 44100, 25200, 9450, 2100, 210],
            [120, 1200, 5400, 14400, 25200, 30240, 25200, 14400, 5400, 1200, 120],
            [45, 450, 2025, 5400, 9450, 11340, 9450, 5400, 2025, 450, 45],
            [10, 100, 450, 1200, 2100, 2520, 2100, 1200, 450, 100, 10],
            [1, 10, 45, 120, 210, 252, 210, 120, 45, 10, 1]
        ]
        
        toplam_agirlik = 1048576
        
        # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!KENDİ YAZDIGIM NUMPY SINIFINDAN PADDİN YAPTIGIM YER !!!!!!!!!!!!!!!!!!!!(GURUR DUYMAK :D )
        padded_gorsel = self.my_np.my_pad(gorsel, 5, 0)
        
        # Sonuç için yeni liste oluştur
        sonuc = []
        for i in range(satir):
            satir_listesi = []
            for j in range(sutun):
                satir_listesi.append(0)
            sonuc.append(satir_listesi)
        
        # Gaussian filtre uygula
        for i in range(satir):
            for j in range(sutun):
                agirlikli_toplam = 0
                
                for a in range(11):
                    for b in range(11):
                        agirlik = gaussian_kernel[a][b]
                        agirlikli_toplam += padded_gorsel[i + a][j + b] * agirlik
                
                son_deger = agirlikli_toplam / toplam_agirlik
                sonuc[i][j] = int(son_deger)
        
        return sonuc
    




    
    def my_laplace_filter(self, gorsel):
        """Kendi yazdığım Laplace filtresi (kenar tespiti)"""
        satir = len(gorsel)
        sutun = len(gorsel[0])
        
        # 5x5 Laplace kernel (daha güçlü kenar tespiti)
        laplace_kernel = [
            [-1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1],
            [-1, -1, 24, -1, -1],
            [-1, -1, -1, -1, -1],
            [-1, -1, -1, -1, -1]
        ]
        # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!KENDİ YAZDIGIM NUMPY SINIFINDAN PADDİNG YAPTIGIM YER !!!!!!!!!!!!!!!!!!!!(GURUR DUYMAK :D )
        padded_gorsel = self.my_np.my_pad(gorsel, 2, 0)
        
        # Sonuç için yeni liste oluştur
        sonuc = []
        for i in range(satir):
            satir_listesi = []
            for j in range(sutun):
                satir_listesi.append(0)
            sonuc.append(satir_listesi)
        
        # Laplace filtre uygula
        for i in range(satir):
            for j in range(sutun):
                toplam = 0
                
                # 5x5 kernel uygula
                for a in range(5):
                    for b in range(5):
                        agirlik = laplace_kernel[a][b]
                        toplam += padded_gorsel[i + a][j + b] * agirlik
                # Negatif değerleri pozitife çevir ve sınırla
                sonuc[i][j] = abs(toplam)
                if sonuc[i][j] > 255:
                    sonuc[i][j] = 255
        return sonuc
    



    
    def my_sobel_filter(self, gorsel):
        """Kendi yazdığım Sobel filtresi (kenar tespiti - yönlü)"""
        satir = len(gorsel)
        sutun = len(gorsel[0])
        
        # 3x3 Sobel X kernel (yatay kenarlar)
        sobel_x = [
            [-1, 0, 1],
            [-2, 0, 2],
            [-1, 0, 1]
        ]
        
        # 3x3 Sobel Y kernel (dikey kenarlar)
        sobel_y = [
            [-1, -2, -1],
            [ 0,  0,  0],
            [ 1,  2,  1]
        ]
        
        # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!KENDİ YAZDIGIM NUMPY SINIFINDAN PADDİNG YAPTIGIM YER !!!!!!!!!!!!!!!!!!!!(GURUR DUYMAK :D )
        padded_gorsel = self.my_np.my_pad(gorsel, 1, 0)
        
        # Sonuç için yeni liste oluştur
        sonuc = []
        for i in range(satir):
            satir_listesi = []
            for j in range(sutun):
                satir_listesi.append(0)
            sonuc.append(satir_listesi)
        
        # Sobel filtre uygula
        for i in range(satir):
            for j in range(sutun):
                gx = 0  # X yönü gradient
                gy = 0  # Y yönü gradient
                
                # 3x3 kernel uygula
                for a in range(3):
                    for b in range(3):
                        piksel = padded_gorsel[i + a][j + b]
                        gx += piksel * sobel_x[a][b]
                        gy += piksel * sobel_y[a][b]
                
                # Gradient büyüklüğünü hesapla (Pythagoras)
                magnitude = (gx**2 + gy**2) ** 0.5
                
                # Sınırla
                if magnitude > 255:
                    magnitude = 255
                
                sonuc[i][j] = int(magnitude)
        
        return sonuc
    




    
    def my_prewitt_filter(self, gorsel):
        """Kendi yazdığım Prewitt filtresi (kenar tespiti - Sobel'e benzer ama daha basit)"""
        satir = len(gorsel)
        sutun = len(gorsel[0])
        
        # 3x3 Prewitt X kernel (yatay kenarlar)
        # Sobel'den farkı: merkez ağırlık yok, hepsi 1
        prewitt_x = [
            [-1, 0, 1],
            [-1, 0, 1],
            [-1, 0, 1]
        ]
        
        # 3x3 Prewitt Y kernel (dikey kenarlar)
        prewitt_y = [
            [-1, -1, -1],
            [ 0,  0,  0],
            [ 1,  1,  1]
        ]
        
        # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!KENDİ YAZDIGIM NUMPY SINIFINDAN PADDİNG YAPTIGIM YER !!!!!!!!!!!!!!!!!!!!(GURUR DUYMAK :D )
        padded_gorsel = self.my_np.my_pad(gorsel, 1, 0)
        
        # Sonuç için yeni liste oluştur
        sonuc = []
        for i in range(satir):
            satir_listesi = []
            for j in range(sutun):
                satir_listesi.append(0)
            sonuc.append(satir_listesi)
        
        # Prewitt filtre uygula
        for i in range(satir):
            for j in range(sutun):
                gx = 0  # X yönü gradient
                gy = 0  # Y yönü gradient
                
                # 3x3 kernel uygula
                for a in range(3):
                    for b in range(3):
                        piksel = padded_gorsel[i + a][j + b]
                        gx += piksel * prewitt_x[a][b]
                        gy += piksel * prewitt_y[a][b]
                
                # Gradient büyüklüğünü hesapla (Pythagoras)
                magnitude = (gx**2 + gy**2) ** 0.5
                
                # Sınırla
                if magnitude > 255:
                    magnitude = 255
                
                sonuc[i][j] = int(magnitude)
        
        return sonuc
    




    
    def my_sharpening_filter(self, gorsel):
        """Kendi yazdığım Sharpening filtresi (Laplacian tabanlı kenar netleştirme)"""
        satir = len(gorsel)
        sutun = len(gorsel[0])
        
        # 3x3 Sharpening kernel (Laplacian tabanlı)
        # Merkez 5, etrafı -1
        sharpening_kernel = [
            [ 0, -1,  0],
            [-1,  5, -1],
            [ 0, -1,  0]
        ]
        
        # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!KENDİ YAZDIGIM NUMPY SINIFINDAN PADDİNG YAPTIGIM YER !!!!!!!!!!!!!!!!!!!!(GURUR DUYMAK :D )
        padded_gorsel = self.my_np.my_pad(gorsel, 1, 0)
        
        # Sonuç için yeni liste oluştur
        sonuc = []
        for i in range(satir):
            satir_listesi = []
            for j in range(sutun):
                satir_listesi.append(0)
            sonuc.append(satir_listesi)
        
        # Sharpening filtre uygula
        for i in range(satir):
            for j in range(sutun):
                toplam = 0
                
                # 3x3 kernel uygula
                for a in range(3):
                    for b in range(3):
                        agirlik = sharpening_kernel[a][b]
                        toplam += padded_gorsel[i + a][j + b] * agirlik
                
                # Sınırla (0-255 arası)
                if toplam < 0:
                    toplam = 0
                elif toplam > 255:
                    toplam = 255
                
                sonuc[i][j] = int(toplam)
        
        return sonuc
    




    
    def my_convolution_filter(self, gorsel, kernel):
        """Kendi yazdığım genel Convolution fonksiyonu (herhangi bir kernel ile çalışır)"""
        satir = len(gorsel)
        sutun = len(gorsel[0])
        
        # Kernel boyutunu al (kernel kare olmalı: 3x3, 5x5, 7x7 vs.)
        kernel_boyutu = len(kernel)
        pad_size = kernel_boyutu // 2  # Örnek: 3x3 için 1, 5x5 için 2
        
        # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!KENDİ YAZDIGIM NUMPY SINIFINDAN PADDİNG YAPTIGIM YER !!!!!!!!!!!!!!!!!!!!(GURUR DUYMAK :D )
        padded_gorsel = self.my_np.my_pad(gorsel, pad_size, 0)
        
        # Sonuç için yeni liste oluştur
        sonuc = []
        for i in range(satir):
            satir_listesi = []
            for j in range(sutun):
                satir_listesi.append(0)
            sonuc.append(satir_listesi)
        
        # Convolution işlemi
        for i in range(satir):
            for j in range(sutun):
                toplam = 0
                
                # Kernel'i uygula
                for a in range(kernel_boyutu):
                    for b in range(kernel_boyutu):
                        agirlik = kernel[a][b]
                        toplam += padded_gorsel[i + a][j + b] * agirlik
                
                # Sınırla (0-255 arası)
                if toplam < 0:
                    toplam = 0
                elif toplam > 255:
                    toplam = 255
                
                sonuc[i][j] = int(toplam)
        
        return sonuc
    




    
    def my_dilation_filter(self, gorsel):
        """Kendi yazdığım Dilation (Yayma) filtresi - Morfolojik işlem"""
        satir = len(gorsel)
        sutun = len(gorsel[0])
        
        # 3x3 structuring element (yapısal eleman - hepsi 1)
        # Yayma: komşuluktaki maksimum değeri al
        kernel_size = 3
        pad_size = kernel_size // 2
        
        # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!KENDİ YAZDIGIM NUMPY SINIFINDAN PADDİNG YAPTIGIM YER !!!!!!!!!!!!!!!!!!!!(GURUR DUYMAK :D )
        padded_gorsel = self.my_np.my_pad(gorsel, pad_size, 0)
        
        # Sonuç için yeni liste oluştur
        sonuc = []
        for i in range(satir):
            satir_listesi = []
            for j in range(sutun):
                satir_listesi.append(0)
            sonuc.append(satir_listesi)
        
        # Dilation uygula (komşulardaki maksimum değeri bul)
        for i in range(satir):
            for j in range(sutun):
                max_deger = 0
                
                # 3x3 bölgedeki maksimum değeri bul
                for a in range(kernel_size):
                    for b in range(kernel_size):
                        piksel_degeri = padded_gorsel[i + a][j + b]
                        if piksel_degeri > max_deger:
                            max_deger = piksel_degeri
                
                sonuc[i][j] = max_deger
        
        return sonuc
    




    
    def my_erosion_filter(self, gorsel):
        """Kendi yazdığım Erosion (Aşındırma) filtresi - Morfolojik işlem"""
        satir = len(gorsel)
        sutun = len(gorsel[0])
        
        # 3x3 structuring element
        # Aşındırma: komşuluktaki minimum değeri al
        kernel_size = 3
        pad_size = kernel_size // 2
        
        # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!KENDİ YAZDIGIM NUMPY SINIFINDAN PADDİNG YAPTIGIM YER !!!!!!!!!!!!!!!!!!!!(GURUR DUYMAK :D )
        padded_gorsel = self.my_np.my_pad(gorsel, pad_size, 255)  # Padding değeri 255 (beyaz)
        
        # Sonuç için yeni liste oluştur
        sonuc = []
        for i in range(satir):
            satir_listesi = []
            for j in range(sutun):
                satir_listesi.append(0)
            sonuc.append(satir_listesi)
        
        # Erosion uygula (komşulardaki minimum değeri bul)
        for i in range(satir):
            for j in range(sutun):
                min_deger = 255
                
                # 3x3 bölgedeki minimum değeri bul
                for a in range(kernel_size):
                    for b in range(kernel_size):
                        piksel_degeri = padded_gorsel[i + a][j + b]
                        if piksel_degeri < min_deger:
                            min_deger = piksel_degeri
                
                sonuc[i][j] = min_deger
        
        return sonuc
    




    
    def my_opening_filter(self, gorsel):
        """Kendi yazdığım Opening (Açma) filtresi - Erosion sonra Dilation"""
        # Opening = Erosion + Dilation
        # Küçük beyaz noktaları (gürültü) temizler
        
        # Önce erosion uygula
        gorsel_erosion = self.my_erosion_filter(gorsel)
        
        # Sonra dilation uygula
        gorsel_opening = self.my_dilation_filter(gorsel_erosion)
        
        return gorsel_opening
    




    
    def my_closing_filter(self, gorsel):
        """Kendi yazdığım Closing (Kapama) filtresi - Dilation sonra Erosion"""
        # Closing = Dilation + Erosion
        # Küçük siyah delikler (boşluklar) doldurur
        
        # Önce dilation uygula
        gorsel_dilation = self.my_dilation_filter(gorsel)
        
        # Sonra erosion uygula
        gorsel_closing = self.my_erosion_filter(gorsel_dilation)
        
        return gorsel_closing
    




    
    def my_contrast_adjustment(self, gorsel, alpha=1.5, beta=0):
        """Kendi yazdığım Kontrast Ayarlama filtresi
        alpha: kontrast çarpanı (1.0 = normal, >1.0 = arttır, <1.0 = azalt)
        beta: parlaklık ekleme (+50 = daha parlak, -50 = daha karanlık)
        """
        satir = len(gorsel)
        sutun = len(gorsel[0])
        
        # Sonuç için yeni liste oluştur
        sonuc = []
        for i in range(satir):
            satir_listesi = []
            for j in range(sutun):
                satir_listesi.append(0)
            sonuc.append(satir_listesi)
        
        # Kontrast ayarlama: yeni_piksel = alpha * eski_piksel + beta
        for i in range(satir):
            for j in range(sutun):
                yeni_deger = alpha * gorsel[i][j] + beta
                
                # Sınırla (0-255 arası)
                if yeni_deger < 0:
                    yeni_deger = 0
                elif yeni_deger > 255:
                    yeni_deger = 255
                
                sonuc[i][j] = int(yeni_deger)
        
        return sonuc
    




    
    def my_contrast_stretching(self, gorsel):
        """Kendi yazdığım Kontrast Germe (Contrast Stretching) filtresi
        Görüntüdeki en küçük ve en büyük piksel değerlerini bulup 0-255 arasına yayar
        """
        satir = len(gorsel)
        sutun = len(gorsel[0])
        
        # Min ve Max değerleri bul
        min_deger = 255
        max_deger = 0
        
        for i in range(satir):
            for j in range(sutun):
                piksel = gorsel[i][j]
                if piksel < min_deger:
                    min_deger = piksel
                if piksel > max_deger:
                    max_deger = piksel
        
        # Eğer tüm pikseller aynıysa, olduğu gibi döndür
        if max_deger == min_deger:
            return gorsel
        
        # Sonuç için yeni liste oluştur
        sonuc = []
        for i in range(satir):
            satir_listesi = []
            for j in range(sutun):
                satir_listesi.append(0)
            sonuc.append(satir_listesi)
        
        # Kontrast germe formülü: yeni = (eski - min) * 255 / (max - min)
        for i in range(satir):
            for j in range(sutun):
                yeni_deger = (gorsel[i][j] - min_deger) * 255 / (max_deger - min_deger)
                sonuc[i][j] = int(yeni_deger)
        
        return sonuc
    




    
    def my_histogram_equalization(self, gorsel):
        """Kendi yazdığım Histogram Eşitleme filtresi
        Görüntünün histogramını düzleştirerek kontrastı arttırır
        """
        satir = len(gorsel)
        sutun = len(gorsel[0])
        
        # 1. Histogram hesapla (0-255 arası her piksel değerinin kaç kere geçtiğini say)
        histogram = []
        for i in range(256):
            histogram.append(0)
        
        for i in range(satir):
            for j in range(sutun):
                piksel_degeri = gorsel[i][j]
                histogram[piksel_degeri] += 1
        
        # 2. Kümülatif histogram hesapla (CDF - Cumulative Distribution Function)
        kumülatif_histogram = []
        for i in range(256):
            kumülatif_histogram.append(0)
        
        kumülatif_histogram[0] = histogram[0]
        for i in range(1, 256):
            kumülatif_histogram[i] = kumülatif_histogram[i-1] + histogram[i]
        
        # 3. Toplam piksel sayısı
        toplam_piksel = satir * sutun
        
        # 4. Normalize edilmiş histogram (yeni piksel değerleri)
        yeni_degerler = []
        for i in range(256):
            yeni_deger = (kumülatif_histogram[i] * 255) / toplam_piksel
            yeni_degerler.append(int(yeni_deger))
        
        # 5. Sonuç için yeni liste oluştur ve yeni değerleri ata
        sonuc = []
        for i in range(satir):
            satir_listesi = []
            for j in range(sutun):
                satir_listesi.append(0)
            sonuc.append(satir_listesi)
        
        for i in range(satir):
            for j in range(sutun):
                eski_deger = gorsel[i][j]
                sonuc[i][j] = yeni_degerler[eski_deger]
        
        return sonuc
    
    def my_esikleme_filter(self, gorsel, esik_degeri=127):
        """Kendi yazdığım Esikleme (Binary Threshold) filtresi
        Piksel degeri esik degerinden buyukse 255, kucukse 0 yapar
        """
        satir = len(gorsel)
        sutun = len(gorsel[0])
        
        # Sonuc icin yeni liste olustur
        sonuc = []
        for i in range(satir):
            satir_listesi = []
            for j in range(sutun):
                satir_listesi.append(0)
            sonuc.append(satir_listesi)
        
        # Esikleme uygula
        for i in range(satir):
            for j in range(sutun):
                if gorsel[i][j] > esik_degeri:
                    sonuc[i][j] = 255  # Beyaz
                else:
                    sonuc[i][j] = 0    # Siyah
        
        return sonuc
    
    def my_perspektif_duzeltme(self, gorsel):
        """Kendi yazdigim Perspektif Duzeltme filtresi
        Goruntunun merkezindeki bir bolgeyi duzeltir (sabit noktalarla)
        """
        import numpy as np
        import cv2
        
        # Gorsel boyutlari
        satir = len(gorsel)
        sutun = len(gorsel[0])
        
        # KAYNAK NOKTALAR (yamuk bir bolge - goruntunun %20-80 arasindaki alan)
        # Sol ust, sag ust, sag alt, sol alt
        src_points = [
            [int(sutun * 0.2), int(satir * 0.2)],   # Sol ust
            [int(sutun * 0.8), int(satir * 0.25)],  # Sag ust (biraz egik)
            [int(sutun * 0.85), int(satir * 0.8)],  # Sag alt (biraz egik)
            [int(sutun * 0.15), int(satir * 0.75)]  # Sol alt (biraz egik)
        ]
        
        # HEDEF NOKTALAR (duzgun dikdortgen)
        # Ayni boyutta ama duz
        dst_points = [
            [int(sutun * 0.2), int(satir * 0.2)],   # Sol ust
            [int(sutun * 0.8), int(satir * 0.2)],   # Sag ust
            [int(sutun * 0.8), int(satir * 0.8)],   # Sag alt
            [int(sutun * 0.2), int(satir * 0.8)]    # Sol alt
        ]
        
        # NumPy array'e cevir
        gorsel_array = np.array(gorsel, dtype=np.uint8)
        src_np = np.float32(src_points)
        dst_np = np.float32(dst_points)
        
        # Perspektif transformasyon matrisi hesapla
        matrix = cv2.getPerspectiveTransform(src_np, dst_np)
        
        # Transformasyon uygula
        sonuc_array = cv2.warpPerspective(gorsel_array, matrix, (sutun, satir))
        
        # Liste'ye geri cevir
        sonuc = sonuc_array.tolist()
        
        return sonuc