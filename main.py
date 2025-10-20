from tkinter import *
from PIL import Image, ImageTk
import commande
import fournisseur
import medicament
import client

# Fonction pour afficher la gestion des COMMANDES
def gestion_commandes():

 commande.afficher_gestion_commandes()
# Fonction pour afficher la gestion des clients
def gestion_clients():

  client.afficher_gestion_clients()
# Fonction pour afficher la gestion des fournisseurs
def gestion_fournisseurs():
    fournisseur.afficher_gestion_fournisseur()

# Fonction pour afficher la gestion des médicaments
def gestion_medicaments():
 medicament.afficher_gestion_medicaments()


fenetre = Tk()

# Menu principal
menu = Menu(fenetre)
fenetre.config(menu=menu)

# Ajout des sous-menus avec les fonctions qui ouvrent une nouvelle fenêtre
menu.add_cascade(label="Gestion Client", command=gestion_clients)
menu.add_cascade(label="Gestion Fournisseur", command=gestion_fournisseurs)
menu.add_cascade(label="Gestion Médicament", command=gestion_medicaments)
menu.add_cascade(label="Gestion Commande", command=gestion_commandes)

fenetre.title(" La Gestion de Pharmacie")
fenetre.config(bg="gray")
fenetre.geometry("490x400")
fenetre.maxsize(800, 600)
fenetre.minsize(300, 200)

 #Charger l'image
image = Image.open("pharmacie-logoo.jpg")
photo = ImageTk.PhotoImage(image)

# Ajouter l'image au centre de la fenêtre
label_image = Label(fenetre, image=photo, bg="gray")  # Créer un Label avec l'image
label_image.place(relx=0.5, rely=0.5, anchor="center")  # Placer l'image au centre de la fenêtre

fenetre.mainloop()
