Exercice : Refroidissement d'une patinoire mobile en climat désertique
  On considère un système frigorifique idéal (cycle inverse de Carnot) utilisé pour maintenir la glace d'une patinoire mobile dans une région aride. Le groupe froid échange de la chaleur entre deux sources thermiques :
 Source chaude (air ambiant) : T_c=380 K (soit 45 C).
 Source froide (dalle de glace) : T_f=266 k (soit -7 C)
 Le système doit extraire une quantité de chaleur Q_f=2500 J par cycle pour compenser les apports thermiques et conserver la couche de glace.
Travail demandé:
  Calculer le coefficient de performance (COP) idéal du système frigorifique.
  Calculer le travail (énergie électrique idéale) W nécessaire pour extraire cette chaleur.
  Déterminer la chaleur Q_c rejetée vers l'air extérieur.
  Écrire un programme Python structuré en programmation orientée objet (POO) (par exemple une classe RefrigerateurCarnot) pour effectuer ces calculs, vérifier la validité des températures (T_c > T_f > 0) et afficher les résultats.
Formules utilisées:
  Coefficient de performance frigorifique : COP = T_f/T_c-T_f
  Travail consommé : W=Q_f/COP 
  Chaleur rejetée vers la source chaude (en valeur absolue, par conservation de l'énergie) : Q_C = Q_F + W
Résultats attendus (ordre de grandeur):
COP: 5.12 (soit environ (512 %) d'efficacité frigorifique idéale).
Travail consommé: W = 488.81 J
Chaleur rejetée : Q_c = 2988.81 J
