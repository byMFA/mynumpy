class MyNumpy:
        #--------------------------------------------------------------------------------------------------------
        #-------------------------------------------ZEROS FONKSİYONUMUZ-------------------------------------------
        #--------------------------------------------------------------------------------------------------------

    def myzeros(self, x, y=None):

        if (y==None): #eğer y değeri girmesse kare matris
                      #olması için girdik ife
            satir_sayisi = x
            sutun_sayisi = x

        else:
            satir_sayisi = x
            sutun_sayisi = y

        # Matrisi olusturuyoruz
        zero_matrixi = []
        for a in range(0,satir_sayisi): 
            satir = [] #burada satır yazdık çünkü sutun sayısınca) 0'ı
                       #[0]
                       #[0,0]
                       #[0,0,0] bu şekilde  adım adım dolduracağız
            for b in range(0,sutun_sayisi):
                satir.append(0) 
                
            zero_matrixi.append(satir)

        return zero_matrixi
         #--------------------------------------------------------------------------------------------------------
         #-------------------------------------------ONES FONKSİYONUMUZ-------------------------------------------
         #--------------------------------------------------------------------------------------------------------

    def myones(self, x, y=None):

        if (y==None): #eğer y değeri girmesse kare matris
                      #olması için girdik ife
            satir_sayisi = x
            sutun_sayisi = x

        else:
            satir_sayisi = x
            sutun_sayisi = y

        # Matrisi oluşturuyoruz
        ones_matrixi = []
        for a in range(0,satir_sayisi): 
            satir = [] #burada satır yazdık çünkü sutun sayısınca) 0'ı
                       #[1]
                       #[1,1]
                       #[1,1,1] bu şekilde  adım adım dolduracağız
            for b in range(0,sutun_sayisi):
                satir.append(1)
            ones_matrixi.append(satir)

        return ones_matrixi
        #--------------------------------------------------------------------------------------------------------
        #-------------------------------------------FULL FONKSİYONUMUZ-------------------------------------------
        #--------------------------------------------------------------------------------------------------------

    def my_full(self, x, y=None, value=0):

        if(y==None):
            satir_sayisi=x
            sutun_sayisi=x
        else:
            satir_sayisi=x
            sutun_sayisi=y

        full_matrisi=[]

        for a in range(0,satir_sayisi):
            satir_matrisi=[]
            for b in range(0,sutun_sayisi):
                satir_matrisi.append(value)
            
            full_matrisi.append(satir_matrisi)


        return full_matrisi
        #--------------------------------------------------------------------------------------------------------
        #-------------------------------------------PAD FONKSİYONUMUZ--------------------------------------------
        #--------------------------------------------------------------------------------------------------------

    
    def my_pad(self,eski_matrix,pad_size,value):

        eski_satir_sayisi = len(eski_matrix)    #girilen matrisin sutun sayısı
        eski_sutun_sayisi = len(eski_matrix[0]) #girilen matrisin satır sayısı

        yeni_sutun_sayisi  = eski_sutun_sayisi + (pad_size * 2) 
        yeni_satir_sayisi = eski_satir_sayisi + (pad_size * 2)

        pad_matrixi = self.my_full(yeni_satir_sayisi , yeni_sutun_sayisi , value=value)  # istenilen değer ile etrafı doldurulmuş yeni matrix

        for a in range (0,eski_satir_sayisi):
            for b in range(0,eski_sutun_sayisi):
                pad_matrixi[pad_size + a][pad_size + b]  = eski_matrix[a][b]

        return pad_matrixi
    
#--------------------------------------------------------------------------------------------------------

#--------------------------------------------------------------------------------------------------------


#deneme = MyNumpy()
#matrisim=[[1,2,3],[4,5,6],[7,8,9],[7,8,9],[1,2,3]]

#print(deneme.my_pad(matrisim,1,9999))



    



 
