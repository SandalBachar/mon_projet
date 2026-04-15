from .operations import addition
def moyenne(liste) :
    somme = 0;
    for i in range(len(liste)):
        somme= somme + liste[i];
    return somme/len(liste);
liste = [1,2,3,4];
def maximum(liste) :
    max = liste[0];
    for i in range(1, len(liste)):
        if liste[i] > max:
            max = liste[i];
    return max;
def minimum(liste) :
    min = liste[0];
    for i in range(1,len(liste)):
        if min < liste[0]:
            min = liste[i];
    return min;
liste = [1,2,3,4];
print(moyenne(liste))
print(maximum(liste))
print(minimum(liste))

def somme_des_carres(liste):
    totale =0 
    for i in range(len(liste)):
        totale = addition(totale , liste[i]**2);
    return totale;

