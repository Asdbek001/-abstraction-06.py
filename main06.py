from abc import ABC,abstractmethod

class Avtomati_savdo(ABC):
#1.Savdo avtomatiga yangi mahsulot qo‘shish imkoniyatini qo‘shing.
    @abstractmethod
    def mahsulot_qoshish(self,mahsulot_nomi):#add product
        pass
#2.Foydalanuvchi noto‘g‘ri mahsulot tanlasa, xatolik chiqarish.
    @abstractmethod
    def xatto_ushlash(self):
        pass
# 3.Foydalanuvchi ortiqcha pul bersa, qaytim qaytarish.
    @abstractmethod
    def qaytim_qytarish(self):
        pass
# 4.Savdo avtomatidan chiqish funksiyasini qo‘shish.
    @abstractmethod
    def chiqish_buyrigi(self):
        pass
# 5.Savdo avtomati ishlashi uchun barcha funksiyalarni yagona kodda jamlash.

class Savdo_avtomati(Avtomati_savdo):
    def __init__(self):
       self.mahsulot_qoshish_list=["Banan","olma","kivi"]
       self.mahsulot_puli=10000

    def mahsulot_qoshish(self, mahsulot_nomi):
        return f"{mahsulot_nomi}mahsulotlar ro'yxatiga muvaffaqiyatli qo'shildi,{self.mahsulot_qoshish_list}"  
    
    def hatto_ushlash(self,mahsulot_nomi):
        if mahsulot_nomi not in self.mahsulot_list:
            return f"Siz ro'yxatda bo'lmagan mahsulotni kiritdingiz."
        else:
            return f"Siz izlagan {mahsulot_nomi} topildi."
        
    def qaytim_qytarish(self,pul:float):
        if pul>self.mahsulot_puli:
           return f"{int(pul)-self.mahsulot_puli}So'm pulingiz qaytarildi."
        else:
            return f"Xaridingiz uchun raxmat!."
    def chiqish_buyrigi(self):
        return f"Xaridingiz uchun raxmat!."
    

mening_mijozim=Savdo_avtomati()
print(mening_mijozim.mahsulot_qoshish("Olma"))
print(mening_mijozim.xatto_ushlash("Kiwi"))
print(mening_mijozim.qaytim_qytarish(float(input("Summani kiriting: "))))
print(mening_mijozim.chiqish_buyrigi())