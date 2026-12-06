# bibliotheques
import csv
import pandas as pd
import os

from pyvis.network import Network
from datetime import datetime

# variables
fichier_entree = "C:/DATA/github/.data/lien_sites_willebrand2.csv"
fichier_sortie = "C:/DATA/github/.data/graphe_liens.html"
fichier_twitter = "C:/DATA/github/.data/liens.xls"
titre_graphique = "liens_hemophilie.html"
weight = 0.5
increment_poids = 0.5
couleur_noeud = "black"
taille_noeud = 1
compteur = 0
liste_nodes = []
df_poids = pd.DataFrame(columns =  ['node', 'poids'])

# creation du graphe
print("{} - Création du graphe".format(datetime.now().strftime("%d/%m/%Y %H:%M:%S")))
h = Network(height="1000px", width="100%", bgcolor="#ffffff", font_color="black")
# dynamiques possible du graphe
# h.barnes_hut()
h.force_atlas_2based()


# Ouverture du fichier de liens
print("{} - Ouverture du fichier de lien".format(datetime.now().strftime("%d/%m/%Y %H:%M:%S")))
df = pd.read_csv(fichier_entree, sep=';', index_col=0, encoding='ansi')

# matrice, ajout des noeuds
print("{} - Ajout des noeuds et liens".format(datetime.now().strftime("%d/%m/%Y %H:%M:%S")))
for index, row in df.iterrows():

    # ajout des noeuds et liens
    for lien in row["liens"].split(","):
        lien = lien.strip().replace('www.','')
        if not df_poids.node.str.match(lien).any():
            df_poids = df_poids.append({'node' : lien, 'poids' : taille_noeud}, ignore_index=True)

    adresse = row["adresse"].strip().replace('www.','')
    if not df_poids.node.str.match(adresse).any():
        df_poids = df_poids.append({'node' : adresse, 'poids' : taille_noeud}, ignore_index=True)
        
# matrice, ajout des poids
print("{} - Ajout des poids".format(datetime.now().strftime("%d/%m/%Y %H:%M:%S")))
for index, row in df.iterrows():

    # ajout des noeuds et liens
    adresse = row["adresse"].strip().replace('www.','')
        
    for lien in row["liens"].split(","):
        df_poids.loc[(df_poids['node'] == adresse),'poids'] += increment_poids
        lien = lien.strip().replace('www.','')
        if df_poids.node.str.match(lien).any():
            df_poids.loc[(df_poids['node'] == lien),'poids'] += increment_poids

df2 = df_poids.set_index("node", drop = False)

# Ecriture du fichier de sortie
print("{} - Ecriture du fichier de sortie".format(datetime.now().strftime("%d/%m/%Y %H:%M:%S")))
if os.path.exists(fichier_twitter):
    os.remove(fichier_twitter)

df2.to_excel(fichier_twitter) 

# Lecture du dataframe pour le graphique
print("{} - Lecture du dataframe pour le graphique".format(datetime.now().strftime("%d/%m/%Y %H:%M:%S")))
for index, row in df.iterrows():
    compteur +=1
    print('ligne {} - noeud : {}'.format(compteur, row["node"]))
    
    # ajout des noeuds et liens
    adresse = row["adresse"].strip().replace('www.','')
    if adresse not in liste_nodes:
        h.add_node(adresse, adresse, size=row["poids"], color=row["couleur"])
        liste_nodes.append(adresse)

    for lien in row["liens"].split(","):
        lien = lien.strip().replace('www.','')
        if lien not in liste_nodes:
            h.add_node(lien, lien, size=df2.loc[lien,"poids"], color=couleur_noeud)      
            liste_nodes.append(lien)
            
        # ajout du lien    
        h.add_edge(adresse, lien, weight=weight)

h.show_buttons()
h.show(titre_graphique)
h.save_graph(fichier_sortie)

print("{} - Dessin du graphe".format(datetime.now().strftime("%d/%m/%Y %H:%M:%S")))