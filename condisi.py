# if True :
#     print ("sampai jumpa lagi")

Username = input("Masukkan Username")
Password = input("Masukkan Password")
print(Username == "bakwan")
print(Password == "goreng")
print(Username == "bakwan" and Password == "goreng")

if Username == "bakwan" and Password == "goreng":
   print("kamu berhasil",Username)

elif Username == "paksep" and Password == "makan bakwan":
   print("Selamat datang",Username)


else:
   print("kamu gagal")
