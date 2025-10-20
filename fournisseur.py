import tkinter as tk
from tkinter import ttk, messagebox, Toplevel
import xml.etree.ElementTree as ET



# Fonction pour ajouter un fournisseur
def ajouter_fournisseur(entry_id_fournisseur, entry_nom_fournisseur, entry_num):
    id_fournisseur = entry_id_fournisseur.get()
    nom_fournisseur = entry_nom_fournisseur.get()
    num_telephone = entry_num.get()

    if not id_fournisseur or not nom_fournisseur or not num_telephone:
        messagebox.showwarning("Avertissement", "Tous les champs doivent être remplis.")
        return

    try:
        # Vérification si le fichier XML existe et chargement
        try:
            tree = ET.parse("pharmacie.xml")
            root = tree.getroot()
        except FileNotFoundError:
            root = ET.Element("pharmacie")


        # Recherche de la section Fournisseurs
        fournisseurs = root.find("Fournisseurs")
        if fournisseurs is None:
            fournisseurs = ET.SubElement(root, "Fournisseurs")

        # Vérification de l'existence de l'ID du fournisseur
        for fournisseur in fournisseurs.findall("Fournisseur"):
            if fournisseur.get("ID_fournisseur") == id_fournisseur:
                messagebox.showerror("Erreur", f"Le fournisseur avec l'ID '{id_fournisseur}' existe déjà.")
                return

        # Ajouter un nouveau fournisseur
        fournisseur = ET.SubElement(fournisseurs, "Fournisseur", ID_fournisseur=id_fournisseur)
        ET.SubElement(fournisseur, "nom_fournisseur").text = nom_fournisseur
        ET.SubElement(fournisseur, "num_telephone").text = num_telephone

        # Sauvegarde du fichier XML
        tree = ET.ElementTree(root)
        tree.write("pharmacie.xml", encoding="utf-8", xml_declaration=True)

        messagebox.showinfo("Succès", " le Fournisseur a été ajouté avec succès.")

        # Effacer les champs de saisie
        entry_id_fournisseur.delete(0, tk.END)
        entry_nom_fournisseur.delete(0, tk.END)
        entry_num.delete(0, tk.END)

    except Exception as e:
        messagebox.showerror("Erreur", f"Une erreur est survenue : {e}")



# Fonction pour lister les fournisseurs
def lister_fournisseurs():
    try:
        tree = ET.parse("pharmacie.xml")
        root = tree.getroot()

        list_window = Toplevel()
        list_window.title("Liste des Fournisseurs")
        list_window.geometry("600x400")

        title_label = tk.Label(list_window, text="Liste des Fournisseurs", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)

        treeview_frame = tk.Frame(list_window)
        treeview_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        treeview = ttk.Treeview(treeview_frame, columns=("ID_fournisseur", "nom_fournisseur", "num_telephone"),
                                show="headings")
        treeview.heading("ID_fournisseur", text="ID Fournisseur")
        treeview.heading("nom_fournisseur", text="Nom Fournisseur")
        treeview.heading("num_telephone", text="Num Téléphone")

        treeview.column("ID_fournisseur", width=100, anchor="center")
        treeview.column("nom_fournisseur", width=200, anchor="center")
        treeview.column("num_telephone", width=150, anchor="center")
        treeview.pack(pady=10, fill=tk.BOTH, expand=True)

        for fournisseur in root.findall("Fournisseurs/Fournisseur"):
            id_fournisseur = fournisseur.get("ID_fournisseur")
            nom_fournisseur = fournisseur.find("nom_fournisseur").text if fournisseur.find(
                "nom_fournisseur") is not None else "Inconnu"
            num_telephone = fournisseur.find("num_telephone").text if fournisseur.find(
                "num_telephone") is not None else "Inconnu"
            treeview.insert("", "end", values=(id_fournisseur, nom_fournisseur, num_telephone))

        btn_modifier = ttk.Button(list_window, text="Modifier", command=lambda: modifier_fournisseur(treeview))
        btn_modifier.pack(side=tk.LEFT, padx=10, pady=20)

        btn_supprimer = ttk.Button(list_window, text="Supprimer", command=lambda: supprimer_fournisseur(treeview))
        btn_supprimer.pack(side=tk.LEFT, padx=10, pady=20)

    except FileNotFoundError:
        messagebox.showerror("Erreur", "Le fichier 'pharmacie.xml' est introuvable.")
    except Exception as e:
        messagebox.showerror("Erreur", f"Une erreur est survenue : {e}")
def modifier_fournisseur(treeview):
    try:
        # Vérifier si un élément est sélectionné
        selected_item = treeview.selection()
        if not selected_item:
            messagebox.showwarning("Avertissement", "Veuillez sélectionner un fournisseur.")
            return

        # Obtenir les données de l'élément sélectionné
        id_fournisseur = treeview.item(selected_item[0], "values")[0]

        # Charger le fichier XML et rechercher le fournisseur correspondant
        tree = ET.parse("pharmacie.xml")
        root = tree.getroot()
        fournisseur = next(
            (f for f in root.findall("Fournisseurs/Fournisseur") if f.get("ID_fournisseur") == id_fournisseur), None
        )

        if not fournisseur:
            messagebox.showerror("Erreur", "Fournisseur introuvable dans le fichier XML.")
            return

        # Création de la fenêtre pour modifier les informations
        modif_window = Toplevel()
        modif_window.title("Modifier un Fournisseur")
        modif_window.geometry("300x200")

        tk.Label(modif_window, text="Nom Fournisseur:").pack(pady=5)
        entry_modif_nom_fournisseur = tk.Entry(modif_window)
        entry_modif_nom_fournisseur.pack(pady=5)
        entry_modif_nom_fournisseur.insert(0, fournisseur.find("nom_fournisseur").text)

        tk.Label(modif_window, text="Num Téléphone:").pack(pady=5)
        entry_modif_num = tk.Entry(modif_window)
        entry_modif_num.pack(pady=5)
        entry_modif_num.insert(0, fournisseur.find("num_telephone").text)

        # Fonction interne pour sauvegarder les modifications
        def sauvegarder_modifications():
            # Récupérer les nouvelles valeurs
            nouveau_nom = entry_modif_nom_fournisseur.get()
            nouveau_num = entry_modif_num.get()

            if not nouveau_nom or not nouveau_num:
                messagebox.showwarning("Avertissement", "Tous les champs doivent être remplis.")
                return

            # Modifier les valeurs dans le fichier XML
            fournisseur.find("nom_fournisseur").text = nouveau_nom
            fournisseur.find("num_telephone").text = nouveau_num
            tree.write("pharmacie.xml", encoding="utf-8", xml_declaration=True)

            # Mettre à jour le Treeview
            treeview.item(selected_item[0], values=(id_fournisseur, nouveau_nom, nouveau_num))

            messagebox.showinfo("Succès",  " le Fournisseur  a été modifié avec succès.")
            modif_window.destroy()

        ttk.Button(modif_window, text="Sauvegarder", command=sauvegarder_modifications).pack(pady=10)

    except Exception as e:
        messagebox.showerror("Erreur", f"Une erreur est survenue : {e}")
def supprimer_fournisseur(treeview):
    try:
        # Vérifier si un fournisseur est sélectionné
        selected_item = treeview.selection()
        if not selected_item:
            messagebox.showwarning("Avertissement", "Veuillez sélectionner un fournisseur a supprimer.")
            return

        # Récupérer l'ID du fournisseur sélectionné
        id_fournisseur = treeview.item(selected_item[0], "values")[0]

        # Charger le fichier XML
        try:
            tree = ET.parse("pharmacie.xml")
            root = tree.getroot()
        except FileNotFoundError:
            messagebox.showerror("Erreur", "Le fichier 'pharmacie.xml' est introuvable.")
            return

        # Trouver et supprimer le fournisseur dans le fichier XML
        fournisseurs = root.find("Fournisseurs")
        if fournisseurs is None:
            messagebox.showwarning("Avertissement", "Aucun fournisseur trouvé dans le fichier XML.")
            return

        fournisseur_trouve = False
        for fournisseur in fournisseurs.findall("Fournisseur"):
            if fournisseur.get("ID_fournisseur") == id_fournisseur:
                fournisseurs.remove(fournisseur)  # Supprimer le fournisseur
                fournisseur_trouve = True
                break

        if not fournisseur_trouve:
            messagebox.showwarning("Avertissement", "Fournisseur introuvable dans le fichier XML.")
            return

        # Trouver et supprimer les médicaments associés
        medicaments = root.find("Médicaments")
        if medicaments is not None:
            medicaments_to_remove = [
                medicament for medicament in medicaments.findall("Médicament")
                if medicament.find("id_fournisseur").text == id_fournisseur
            ]
            for medicament in medicaments_to_remove:
                medicaments.remove(medicament)

        # Sauvegarder les modifications dans le fichier XML
        tree.write("pharmacie.xml", encoding="utf-8", xml_declaration=True)

        # Supprimer l'élément du Treeview
        treeview.delete(selected_item[0])

        # Afficher un message de succès
        messagebox.showinfo(
            "Succès", f" le Fournisseur avec ID {id_fournisseur} et ses médicaments associés ont été supprimés avec succès."
        )

    except Exception as e:
        messagebox.showerror("Erreur", f"Une erreur est survenue : {e}")


# Interface principale
def afficher_gestion_fournisseur():
    global entry_id_fournisseur, entry_nom_fournisseur, entry_num

    root = Toplevel()
    root.title("Gestion des fournisseurs")
    root.geometry("500x300")

    frame = tk.Frame(root)
    frame.pack(pady=20)

    tk.Label(frame, text="ID fournisseur:").grid(row=0, column=0, padx=10, pady=5, sticky="w")
    entry_id_fournisseur = tk.Entry(frame, width=30)
    entry_id_fournisseur.grid(row=0, column=1, padx=10, pady=5)

    tk.Label(frame, text="Nom fournisseur:").grid(row=1, column=0, padx=10, pady=5, sticky="w")
    entry_nom_fournisseur = tk.Entry(frame, width=30)
    entry_nom_fournisseur.grid(row=1, column=1, padx=10, pady=5)

    tk.Label(frame, text="Num Téléphone:").grid(row=2, column=0, padx=10, pady=5, sticky="w")
    entry_num = tk.Entry(frame, width=30)
    entry_num.grid(row=2, column=1, padx=10, pady=5)

    ttk.Button(root, text="Ajouter un fournisseur",
               command=lambda: ajouter_fournisseur(entry_id_fournisseur, entry_nom_fournisseur, entry_num)).pack(
        pady=10)

    ttk.Button(root, text="Lister les fournisseurs", command=lister_fournisseurs).pack(pady=10)



