#26.02.2025
#OOP

class Telefon:
    kamera=0
    def __init__(self,telNomi,telXotirasi,aloqaBormi,smsBormi):
        self.nomi=telNomi
        self.xotirasi=telXotirasi
        self.aloqa=aloqaBormi
        self.sms=smsBormi   
        
        
    def kameraOrnatish(self,kameraSoni):
        self.kamera=kameraSoni
         
        
telefon1=Telefon("Nokia 1110","128Kb","Bor","Bor")
telefon1.kameraOrnatish(3)

telefon2=Telefon("Nokia 1228","256Kb","Bor","Bor") 

print("Telefon nomi",telefon1.nomi)
print("Kameralari soni",telefon1.kamera)

print("Telefon nomi",telefon2.nomi)















    
#     batareyaFoizi=100
#     def  __init__(self,):
#        arg1.nomi=
# # class Telefon:
#    nomi=""
#     model="S25"
#     xotira=128
# telefon1=Telefon()
# telefon2=Telefon()
# telefon2.nomi="Apple"

# print(telefon2.nomi)
# print(telefon2.model)
# print(telefon2.xotira)