class numero:
  def __init__(self,numero):
    self.numero = numero
    
  def evaluarnumero(self):
    if self.numero & 1:
        print ("es inpar")
        if self.numero == 7:
         print ("\neste numero es un comodin")
    else:
        print("es par")
        if self.numero == 10:
         print ("\nel numero es 10")
        
  def sumarnumero(self,numero):
    return self.numero + numero
  
if __name__ == "__main__":
  
  numeroaevaluar = numero(int(input("ingrese numero: \n")))
  numeroaevaluar.evaluarnumero()
  sumarealizada = numeroaevaluar.sumarnumero(4)
  print("la suma realizada",sumarealizada)
  