class Point3d:
    def afficher_info(self):
        print(" x " , self.x ,"y :" , self.y , "z :" , self.z)
    def __init__(self, x, y,z):
        self.x = x
        self.y = y
        self.z = z
    def sedeplacer (self , x1, y1, z1):
        self.x = self.x + x1
        self.y = self.y + y1
        self.z = self.z + z1
    def calculerdistance (self , x , z, y):
        distance = ((self.x - x)**2 + (self.y - y)**2 + (self.z - z)**2)**0.5
        return distance
a3D= Point3d(1,2,3)
b3D= Point3d(4,5,6)
print ("les information de premier point :")
a3D.afficher_info()
print ("les information du deuxieme point :")
b3D.afficher_info()
print("apres le deplacement du premier point ")
a3D.sedeplacer(1,1,1)
a3D.afficher_info()
print("apres le deplacement du deuxieme point ")
b3D.sedeplacer(-1,-1,-1)
b3D.afficher_info()
distance = a3D.calculerdistance(4,5,6)
print("calcul du distance :")
print ("la distance est egale a : ",distance)

print ("=========== exercice 2  ====================")
class Produit :
    nom = "";
    prix = 0;
    description = "";
    def __init__(self, nom , prix , description) :
        self.nom = nom ;
        self.prix = prix;
        self.description = description ;
    def afficher_info(self):
        print(" nom :" , self.nom  ,"prix :" , self.prix , "prix :" , self.description)
    def modifierprix(self , prix ) :
        self.prix = float(prix)
    def ajourdescription (self , description):
        self.description = description
print("les informatiion de premier produit") 
p1 = Produit("creme" , 12.21 , "pour nourir la peau ")
p1.afficher_info()
p1.modifierprix(100)
p1.afficher_info()
p1.ajourdescription("la description est mis a jour")
p1.afficher_info();
print("les inforamations de deuxieme produit")
p3 = Produit("creme" , 200.21 , "pour nourir la peau ")
p3.afficher_info()
p3.modifierprix(20010)
p3.afficher_info()
p3.ajourdescription("la description est mis a jour")
p3.afficher_info();
print("les information de troisieme prodruit")
p2 = Produit("creme" , 200.21 , "pour nourir la peau ")
p2.afficher_info()
p2.modifierprix(10200)
p2.afficher_info()
p2.ajourdescription("la description est mis a jour")
p2.afficher_info();  


        