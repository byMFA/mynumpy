# mynumpy

## Assignment code

I wrote this code last year for an image processing assignment and wanted to share it here too.

[my_numpy.py](my_numpy.py) contains my list-based implementations of:

- `myzeros`: create a matrix filled with zeros.
- `myones`: create a matrix filled with ones.
- `my_full`: fill a matrix with a chosen value.
- `my_pad`: add a constant border around a matrix.

```python
from my_numpy import MyNumpy

my_np = MyNumpy()
print(my_np.myzeros(2, 3))
# [[0, 0, 0], [0, 0, 0]]

print(my_np.my_pad([[1, 2], [3, 4]], 1, 0))
# [[0, 0, 0, 0], [0, 1, 2, 0], [0, 3, 4, 0], [0, 0, 0, 0]]
```

These functions use Python lists and loops and do not require NumPy. They are learning exercises, with a smaller scope than NumPy's API.

## Image processing filters

[my_filters.py](my_filters.py) is another part of the same assignment. It includes mean, median and Gaussian smoothing; Laplace, Sobel and Prewitt edge detection; sharpening and convolution; dilation, erosion, opening and closing; contrast adjustment, contrast stretching, histogram equalization and binary thresholding.

The list-based filters can be used directly:

```python
from my_filters import MyFilters

filters = MyFilters()
image = [[0, 100, 150], [200, 50, 255]]
print(filters.my_esikleme_filter(image, esik_degeri=127))
# [[0, 0, 255], [255, 0, 255]]
```

Mean and median filtering modify the input list, so pass a copy if you want to keep the original. These are the assignment implementations, including their original comments, rather than exact replacements for OpenCV functions.

The module also contains perspective correction using fixed source and destination points. That method requires NumPy and OpenCV (`pip install numpy opencv-python`); the other filters use Python lists and the `MyNumpy` helpers.

The desktop interface and its OpenCV comparisons will be added separately.

## Original zeros notes

Bu resposi’de NumPy’ın içindeki kendi zeros fonksiyonumuzu yazıyoruz. Amacımız da mantığını anlamak.

1– İlk adım: Kullanıcıdan satır ve sütun sayısını girmesini istiyoruz.  
2– Eğer sadece satır sayısını girmişse, if ile ne girdiğini teyit edip, satır sayısını sütuna eşitleyerek kare matris oluşturacağımızı anlıyoruz.  
3– For döngülerine geçerken ilk olarak ana matrisimizi, yani zero matrisimizi oluşturuyoruz.  
4– For içine açtığımız diğer for ile ana matrisin içindeki satır matrislerini oluşturuyoruz.  
5– Adım adım satır matrisine 0’ları ekliyoruz.  
6– Satır matrisini ana matrise ekliyoruz ve döngü bu şekilde devam ediyor.  
7– En son return ediyoruz.
