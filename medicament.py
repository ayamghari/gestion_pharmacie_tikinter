import tkinter as tk
from tkinter import ttk, messagebox, Toplevel
import xml.etree.ElementTree as ET


# Fonction pour ajouter un médicament
def ajouter_medicament(entry_id, entry_nom, entry_quantite, entry_fournisseur, entry_prix):
    id_medicament = entry_id.get()
    nom_medicament = entry_nom.get()
    quantite_stock = entry_quantite.get()
    id_fournisseur = entry_fournisseur.get()
    prix = entry_prix.get()

    if not id_medicament or not nom_medicament or not quantite_stock or not id_fournisseur or not prix:
        messagebox.showwarning("Avertissement", "Tous les champs doivent être remplis.")
        return

    try:
        # Vérification si le fichier XML existe et chargement
        try:
            tree = ET.parse("pharmacie.xml")
            root = tree.getroot()
        except FileNotFoundError:
            root = ET.Element("pharmacie")

        # Vérification de l'existence du fournisseur
        fournisseurs = root.find("Fournisseurs")
        if fournisseurs is not None:
            fournisseur_existe = False
            for fournisseur in fournisseurs.findall("Fournisseur"):
                if fournisseur.get("ID_fournisseur") == id_fournisseur:
                    fournisseur_existe = True
                    break
            if not fournisseur_existe:
                messagebox.showwarning("Avertissement", f"Le fournisseur avec l'ID '{id_fournisseur}' n'existe pas.")
                return

        # Recherche de la section Médicaments
        medicaments = root.find("Médicaments")
        if medicaments is None:
            medicaments = ET.SubElement(root, "Médicaments")

        # Vérification de l'existence du médicament
        for medicament in medicaments.findall("Médicament"):
            if medicament.get("ID_medicament") == id_medicament:
                messagebox.showwarning("Avertissement", f"Le médicament avec l'ID {id_medicament} existe déjà.")
                return

        # Ajouter un nouveau médicament
        medicament = ET.SubElement(medicaments, "Médicament", ID_medicament=id_medicament)
        ET.SubElement(medicament, "nom_medicament").text = nom_medicament
        ET.SubElement(medicament, "quantite_stock").text = quantite_stock
        ET.SubElement(medicament, "id_fournisseur").text = id_fournisseur
        ET.SubElement(medicament, "prix").text = prix

        # Sauvegarde du fichier XML
        tree = ET.ElementTree(root)
        tree.write("pharmacie.xml", encoding="utf-8", xml_declaration=True)

        messagebox.showinfo("Succès", "le Médicament  a été ajouté avec succès.")

        # Effacer les champs de saisie
        entry_id.delete(0, tk.END)
        entry_nom.delete(0, tk.END)
        entry_quantite.delete(0, tk.END)
        entry_fournisseur.delete(0, tk.END)
        entry_prix.delete(0, tk.END)

    except Exception as e:
        messagebox.showerror("Erreur", f"Une erreur est survenue : {e}")


# Fonction pour supprimer un médicament
def supprimer_medicament(treeview):
    try:
        # Vérifier si un médicament est sélectionné
        selected_item = treeview.selection()
        if not selected_item:
            messagebox.showwarning("Avertissement", "Veuillez sélectionner un médicament.")
            return

        # Obtenir l'ID du médicament sélectionné
        id_medicament = treeview.item(selected_item[0], "values")[0]

        # Charger le fichier XML
        try:
            tree = ET.parse("pharmacie.xml")
            root = tree.getroot()
        except FileNotFoundError:
            messagebox.showerror("Erreur", "Le fichier 'pharmacie.xml' est introuvable.")
            return

        # Rechercher et supprimer le médicament dans la section <Médicaments>
        medicaments = root.find("Médicaments")
        if medicaments is None:
            messagebox.showwarning("Avertissement", "Il n'y a pas de médicaments dans le fichier.")
            return

        medicament_trouve = False
        for medicament in medicaments.findall("Médicament"):
            if medicament.get("ID_medicament") == id_medicament:
                medicaments.remove(medicament)  # Supprimer le médicament trouvé
                medicament_trouve = True
                break

        if not medicament_trouve:
            messagebox.showwarning("Avertissement", "Médicament introuvable dans le fichier XML.")
            return

        # Rechercher et supprimer les commandes associées au médicament
        commandes = root.find("Commandes")
        if commandes is not None:
            commandes_to_remove = [
                commande for commande in commandes.findall("Commande")
                if commande.find("ID_medicament").text == id_medicament
            ]
            for commande in commandes_to_remove:
                commandes.remove(commande)

        # Sauvegarder les modifications dans le fichier XML
        tree.write("pharmacie.xml", encoding="utf-8", xml_declaration=True)

        # Supprimer l'élément du Treeview
        treeview.delete(selected_item[0])

        # Afficher un message de succès
        messagebox.showinfo(
            "Succès",
            f" le Médicament avec ID {id_medicament} et ses commandes associées ont été supprimés avec succès."
        )

    except Exception as e:
        messagebox.showerror("Erreur", f"Une erreur est survenue : {e}")



# Fonction pour modifier un médicament
def modifier_medicament(treeview):
    try:
        selected_item = treeview.selection()
        if not selected_item:
            messagebox.showwarning("Avertissement", "Veuillez sélectionner un médicament.")
            return

        # Obtenir les données du médicament sélectionné
        id_medicament = treeview.item(selected_item[0], "values")[0]
        tree = ET.parse("pharmacie.xml")
        root = tree.getroot()
        medicament = next((m for m in root.findall("Médicaments/Médicament") if m.get("ID_medicament") == id_medicament), None)

        if not medicament:
            messagebox.showerror("Erreur", "Médicament introuvable dans le fichier XML.")
            return

        # Fenêtre pour modifier les informations
        modif_window = Toplevel()
        modif_window.title("Modifier un Médicament")
        modif_window.geometry("300x200")

        tk.Label(modif_window, text="Nom Médicament:").pack(pady=5)
        entry_modif_nom = tk.Entry(modif_window)
        entry_modif_nom.pack(pady=5)
        entry_modif_nom.insert(0, medicament.find("nom_medicament").text)

        tk.Label(modif_window, text="Quantité Stock:").pack(pady=5)
        entry_modif_quantite = tk.Entry(modif_window)
        entry_modif_quantite.pack(pady=5)
        entry_modif_quantite.insert(0, medicament.find("quantite_stock").text)

        tk.Label(modif_window, text="ID Fournisseur:").pack(pady=5)
        entry_modif_fournisseur = tk.Entry(modif_window)
        entry_modif_fournisseur.pack(pady=5)
        entry_modif_fournisseur.insert(0, medicament.find("id_fournisseur").text)

        tk.Label(modif_window, text="Prix:").pack(pady=5)
        entry_modif_prix = tk.Entry(modif_window)
        entry_modif_prix.pack(pady=5)
        entry_modif_prix.insert(0, medicament.find("prix").text)

        def sauvegarder_modifications():
            medicament.find("nom_medicament").text = entry_modif_nom.get()
            medicament.find("quantite_stock").text = entry_modif_quantite.get()
            medicament.find("id_fournisseur").text = entry_modif_fournisseur.get()
            medicament.find("prix").text = entry_modif_prix.get()
            tree.write("pharmacie.xml", encoding="utf-8", xml_declaration=True)
            messagebox.showinfo("Succès", " le Médicament  a été modifié avec succès.")
            treeview.item(selected_item, values=(id_medicament, entry_modif_nom.get(), entry_modif_quantite.get(), entry_modif_fournisseur.get(), entry_modif_prix.get()))
            modif_window.destroy()

        ttk.Button(modif_window, text="Sauvegarder", command=sauvegarder_modifications).pack(pady=10)

    except Exception as e:
        messagebox.showerror("Erreur", f"Une erreur est survenue : {e}")


# Fonction pour lister les médicaments
def lister_medicaments():
    try:
        tree = ET.parse("pharmacie.xml")
        root = tree.getroot()

        list_window = Toplevel()
        list_window.title("Liste des Médicaments")
        list_window.geometry("600x400")

        title_label = tk.Label(list_window, text="Liste des Médicaments", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)

        treeview_frame = tk.Frame(list_window)
        treeview_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        treeview = ttk.Treeview(treeview_frame, columns=("ID_medicament", "nom_medicament", "quantite_stock", "id_fournisseur", "prix"), show="headings")
        treeview.heading("ID_medicament", text="ID Médicament")
        treeview.heading("nom_medicament", text="Nom Médicament")
        treeview.heading("quantite_stock", text="Quantité Stock")
        treeview.heading("id_fournisseur", text="ID Fournisseur")
        treeview.heading("prix", text="Prix")

        treeview.column("ID_medicament", width=100, anchor="center")
        treeview.column("nom_medicament", width=150, anchor="center")
        treeview.column("quantite_stock", width=100, anchor="center")
        treeview.column("id_fournisseur", width=100, anchor="center")
        treeview.column("prix", width=100, anchor="center")
        treeview.pack(pady=10, fill=tk.BOTH, expand=True)

        for medicament in root.findall("Médicaments/Médicament"):
            values = (
                medicament.get("ID_medicament"),
                medicament.find("nom_medicament").text if medicament.find("nom_medicament") is not None else "Inconnu",
                medicament.find("quantite_stock").text if medicament.find("quantite_stock") is not None else "Inconnu",
                medicament.find("id_fournisseur").text if medicament.find("id_fournisseur") is not None else "Inconnu",
                medicament.find("prix").text if medicament.find("prix") is not None else "Inconnu"
            )
            treeview.insert("", "end", values=values)

        btn_modifier = ttk.Button(list_window, text="Modifier", command=lambda: modifier_medicament(treeview))
        btn_modifier.pack(side=tk.LEFT, padx=10, pady=20)

        btn_supprimer = ttk.Button(list_window, text="Supprimer", command=lambda: supprimer_medicament(treeview))
        btn_supprimer.pack(side=tk.LEFT, padx=10, pady=20)

    except FileNotFoundError:
        messagebox.showerror("Erreur", "Le fichier 'pharmacie.xml' est introuvable.")
    except Exception as e:
        messagebox.showerror("Erreur", f"Une erreur est survenue : {e}")


# Fonction pour afficher la gestion des médicaments
def afficher_gestion_medicaments():
    root = Toplevel()
    root.title("Gestion des Médicaments")
    root.geometry("500x300")

    frame = tk.Frame(root)
    frame.pack(pady=20)

    label_id = tk.Label(frame, text="ID Médicament:")
    label_id.grid(row=0, column=0, padx=10, pady=5, sticky="w")
    entry_id = tk.Entry(frame, width=30)
    entry_id.grid(row=0, column=1, padx=10, pady=5)

    label_nom = tk.Label(frame, text="Nom Médicament:")
    label_nom.grid(row=1, column=0, padx=10, pady=5, sticky="w")
    entry_nom = tk.Entry(frame, width=30)
    entry_nom.grid(row=1, column=1, padx=10, pady=5)

    label_quantite = tk.Label(frame, text="Quantité Stock:")
    label_quantite.grid(row=2, column=0, padx=10, pady=5, sticky="w")
    entry_quantite = tk.Entry(frame, width=30)
    entry_quantite.grid(row=2, column=1, padx=10, pady=5)

    label_fournisseur = tk.Label(frame, text="ID Fournisseur:")
    label_fournisseur.grid(row=3, column=0, padx=10, pady=5, sticky="w")
    entry_fournisseur = tk.Entry(frame, width=30)
    entry_fournisseur.grid(row=3, column=1, padx=10, pady=5)

    label_prix = tk.Label(frame, text="Prix:")
    label_prix.grid(row=4, column=0, padx=10, pady=5, sticky="w")
    entry_prix = tk.Entry(frame, width=30)
    entry_prix.grid(row=4, column=1, padx=10, pady=5)

    btn_ajouter = ttk.Button(root, text="Ajouter un médicament", command=lambda: ajouter_medicament(entry_id, entry_nom, entry_quantite, entry_fournisseur, entry_prix))
    btn_ajouter.pack(pady=10)

    btn_lister = ttk.Button(root, text="Lister les médicaments", command=lister_medicaments)
    btn_lister.pack(pady=10)
