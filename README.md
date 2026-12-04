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

These functions use Python lists and loops and do not require NumPy. They are learning exercises, with a smaller scope than NumPy's API. The image filters and desktop interface from the same assignment will be added separately.

## Original zeros notes

Bu resposi’de NumPy’ın içindeki kendi zeros fonksiyonumuzu yazıyoruz. Amacımız da mantığını anlamak.

1– İlk adım: Kullanıcıdan satır ve sütun sayısını girmesini istiyoruz.  
2– Eğer sadece satır sayısını girmişse, if ile ne girdiğini teyit edip, satır sayısını sütuna eşitleyerek kare matris oluşturacağımızı anlıyoruz.  
3– For döngülerine geçerken ilk olarak ana matrisimizi, yani zero matrisimizi oluşturuyoruz.  
4– For içine açtığımız diğer for ile ana matrisin içindeki satır matrislerini oluşturuyoruz.  
5– Adım adım satır matrisine 0’ları ekliyoruz.  
6– Satır matrisini ana matrise ekliyoruz ve döngü bu şekilde devam ediyor.  
7– En son return ediyoruz.
