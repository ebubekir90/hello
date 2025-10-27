for i in range(1,11):#1 den 10 a kadar sayılarla çarpım tablosu yaptım.
    for j in range(1,11):
        sonuc = i*j
        print(sonuc)

ind=1
while ind<11: #11 den küçük 2 ile tam bölünen sayıları bulma
    if ind%2==0:
        print(ind)
        ind=ind+1

nums=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
for i in nums: #listedeki sayılardan 10 dan küçük ve 2 ile tam bölünenleri bulma
    if i%2==0 and i<10:
        print(i)

