import requests

import maths.operations as ops
print(ops.addition(5, 3))
print(ops.soustraction(5, 3))
print(ops.multiplication(5, 3))
import maths.statistiques as stats
liste = [10, 20, 30, 40, 50]
print(stats.moyenne(liste))
print(stats.maximum(liste))
print(stats.minimum(liste))
import utils.string_utils as str_utils
print(str_utils.inverser_chaine("Bonjour tout le monde"))
print(str_utils.compter_mots("Bonjour tout le monde")) 

def tester_requete(url: str):
    """Teste une requête HTTP GET simple avec requests."""
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
                        print("Requête réussie !")
                        print("Contenu (premiers 300 caractères) :")
                        print(response.text[:300])
        else:
            print(f"Erreur HTTP : {response.status_code}") 
    except Exception as e:
        print(f"Erreur de connexion : {e}")

