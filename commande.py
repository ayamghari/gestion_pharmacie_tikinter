import tkinter as tk
from tkinter import ttk, messagebox, Toplevel
import xml.etree.ElementTree as ET
from datetime import datetime





# Fonction pour ajouter une commande
def ajouter_commande(entry_id, entry_date, entry_client, entry_medicament):
    id_commande = entry_id.get()
    date_commande = entry_date.get()
    id_client = entry_client.get()
    id_medicament = entry_medicament.get()

    if not id_commande or not date_commande or not id_client or not id_medicament:
        messagebox.showwarning("Avertissement", "Tous les champs doivent être remplis.")
        return

    # Vérification de la validité de la date
    try:
        # Parse la date pour vérifier le format
        datetime.strptime(date_commande, "%d/%m/%Y")
    except ValueError:
        messagebox.showwarning("Avertissement", "La date doit être au format JJ/MM/AAAA .")
        return

    try:
        # Vérification si le fichier XML existe et chargement
        try:
            tree = ET.parse("pharmacie.xml")
            root = tree.getroot()
        except FileNotFoundError:
            root = ET.Element("pharmacie")

        # Vérification de l'existence des sections Commandes, Clients et Médicaments
        commandes = root.find("Commandes")
        if commandes is None:
            commandes = ET.SubElement(root, "Commandes")

        clients = root.find("Clients")
        if clients is None:
            clients = ET.SubElement(root, "Clients")

        medicaments = root.find("Médicaments")
        if medicaments is None:
            medicaments = ET.SubElement(root, "Médicaments")

        # Vérification de l'existence de l'ID commande
        for commande in commandes.findall("Commande"):
            if commande.get("ID_commande") == id_commande:
                messagebox.showwarning("Avertissement", f"La commande avec l'ID {id_commande} existe déjà.")
                return

        # Vérification de l'existence de l'ID client
        client_existe = False
        for client in clients.findall("Client"):
            if client.get("ID_client") == id_client:
                client_existe = True
                break
        if not client_existe:
            messagebox.showwarning("Avertissement", f"Le client avec l'ID {id_client} n'existe pas.")
            return

        # Vérification de l'existence de l'ID médicament
        medicament_existe = False
        for medicament in medicaments.findall("Médicament"):
            if medicament.get("ID_medicament") == id_medicament:
                medicament_existe = True
                break
        if not medicament_existe:
            messagebox.showwarning("Avertissement", f"Le médicament avec l'ID {id_medicament} n'existe pas.")
            return

        # Ajouter une nouvelle commande
        commande = ET.SubElement(commandes, "Commande", ID_commande=id_commande)
        ET.SubElement(commande, "date_commande").text = date_commande
        ET.SubElement(commande, "ID_client").text = id_client
        ET.SubElement(commande, "ID_medicament").text = id_medicament

        # Sauvegarde du fichier XML
        tree = ET.ElementTree(root)
        tree.write("pharmacie.xml", encoding="utf-8", xml_declaration=True)

        messagebox.showinfo("Succès", " La Commande a été ajoutée avec succès.")

        # Effacer les champs de saisie
        entry_id.delete(0, tk.END)
        entry_date.delete(0, tk.END)
        entry_client.delete(0, tk.END)
        entry_medicament.delete(0, tk.END)

    except Exception as e:
        messagebox.showerror("Erreur", f"Une erreur est survenue : {e}")


# Fonction pour supprimer une commande
def supprimer_commande(treeview):
    try:
        selected_item = treeview.selection()
        if not selected_item:
            messagebox.showwarning("Avertissement", "Veuillez sélectionner une commande.")
            return

        # Obtenir l'ID de la commande sélectionnée
        id_commande = treeview.item(selected_item[0], "values")[0]

        # Charger et modifier le fichier XML
        tree = ET.parse("pharmacie.xml")
        root = tree.getroot()

        # Rechercher la commande à supprimer dans la section <Commandes>
        commandes = root.find("Commandes")
        if commandes is None:
            messagebox.showwarning("Avertissement", "Il n'y a pas de commandes dans le fichier.")
            return

        for commande in commandes.findall("Commande"):
            if commande.get("ID_commande") == id_commande:
                commandes.remove(commande)  # Supprimer la commande trouvée
                tree.write("pharmacie.xml", encoding="utf-8", xml_declaration=True)
                messagebox.showinfo("Succès", f"Commande {id_commande} supprimée avec succès.")
                treeview.delete(selected_item)  # Supprimer l'élément de la vue
                return

        messagebox.showwarning("Avertissement", "Commande introuvable dans le fichier XML.")

    except Exception as e:
        messagebox.showerror("Erreur", f"Une erreur est survenue : {e}")


# Fonction pour modifier une commande
def modifier_commande(treeview):
    try:
        selected_item = treeview.selection()
        if not selected_item:
            messagebox.showwarning("Avertissement", "Veuillez sélectionner une commande.")
            return

        # Obtenir les données de la commande sélectionnée
        id_commande = treeview.item(selected_item[0], "values")[0]
        tree = ET.parse("pharmacie.xml")
        root = tree.getroot()
        commande = next((c for c in root.findall("Commandes/Commande") if c.get("ID_commande") == id_commande), None)

        if not commande:
            messagebox.showerror("Erreur", "Commande introuvable dans le fichier XML.")
            return

        # Fenêtre pour modifier les informations
        modif_window = Toplevel()
        modif_window.title("Modifier une Commande")
        modif_window.geometry("300x250")

        tk.Label(modif_window, text="Date Commande:").pack(pady=5)
        entry_modif_date = tk.Entry(modif_window)
        entry_modif_date.pack(pady=5)
        entry_modif_date.insert(0, commande.find("date_commande").text)

        tk.Label(modif_window, text="ID Client:").pack(pady=5)
        entry_modif_client = tk.Entry(modif_window)
        entry_modif_client.pack(pady=5)
        entry_modif_client.insert(0, commande.find("ID_client").text)

        tk.Label(modif_window, text="ID Médicament:").pack(pady=5)
        entry_modif_medicament = tk.Entry(modif_window)
        entry_modif_medicament.pack(pady=5)
        entry_modif_medicament.insert(0, commande.find("ID_medicament").text)

        def sauvegarder_modifications():
            commande.find("date_commande").text = entry_modif_date.get()
            commande.find("ID_client").text = entry_modif_client.get()
            commande.find("ID_medicament").text = entry_modif_medicament.get()
            tree.write("pharmacie.xml", encoding="utf-8", xml_declaration=True)
            messagebox.showinfo("Succès", "Commande modifiée avec succès.")
            treeview.item(selected_item, values=(id_commande, entry_modif_date.get(), entry_modif_client.get(), entry_modif_medicament.get()))
            modif_window.destroy()

        ttk.Button(modif_window, text="Sauvegarder", command=sauvegarder_modifications).pack(pady=10)

    except Exception as e:
        messagebox.showerror("Erreur", f"Une erreur est survenue : {e}")


# Fonction pour lister les commandes
def lister_commandes():
    try:
        tree = ET.parse("pharmacie.xml")
        root = tree.getroot()

        list_window = Toplevel()
        list_window.title("Liste des Commandes")
        list_window.geometry("600x400")

        title_label = tk.Label(list_window, text="Liste des Commandes", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)

        treeview_frame = tk.Frame(list_window)
        treeview_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        treeview = ttk.Treeview(treeview_frame, columns=("ID_commande", "date_commande", "ID_client", "ID_medicament"), show="headings")
        treeview.heading("ID_commande", text="ID Commande")
        treeview.heading("date_commande", text="Date Commande")
        treeview.heading("ID_client", text="ID Client")
        treeview.heading("ID_medicament", text="ID Médicament")

        treeview.column("ID_commande", width=100, anchor="center")
        treeview.column("date_commande", width=150, anchor="center")
        treeview.column("ID_client", width=100, anchor="center")
        treeview.column("ID_medicament", width=150, anchor="center")
        treeview.pack(pady=10, fill=tk.BOTH, expand=True)

        for commande in root.findall("Commandes/Commande"):
            id_commande = commande.get("ID_commande")
            date_commande = commande.find("date_commande").text if commande.find("date_commande") is not None else "Inconnue"
            id_client = commande.find("ID_client").text if commande.find("ID_client") is not None else "Inconnu"
            id_medicament = commande.find("ID_medicament").text if commande.find("ID_medicament") is not None else "Inconnu"
            treeview.insert("", "end", values=(id_commande, date_commande, id_client, id_medicament))

        btn_modifier = ttk.Button(list_window, text="Modifier", command=lambda: modifier_commande(treeview))
        btn_modifier.pack(side=tk.LEFT, padx=10, pady=20)

        btn_supprimer = ttk.Button(list_window, text="Supprimer", command=lambda: supprimer_commande(treeview))
        btn_supprimer.pack(side=tk.LEFT, padx=10, pady=20)

    except FileNotFoundError:
        messagebox.showerror("Erreur", "Le fichier 'pharmacie.xml' est introuvable.")
    except Exception as e:
        messagebox.showerror("Erreur", f"Une erreur est survenue : {e}")


# Fonction pour afficher la gestion des commandes
def afficher_gestion_commandes():
    root = Toplevel()
    root.title("Gestion des Commandes")
    root.geometry("500x300")

    frame = tk.Frame(root)
    frame.pack(pady=20)

    label_id = tk.Label(frame, text="ID Commande:")
    label_id.grid(row=0, column=0, padx=10, pady=5, sticky="w")
    entry_id = tk.Entry(frame, width=30)
    entry_id.grid(row=0, column=1, padx=10, pady=5)

    label_date = tk.Label(frame, text="Date Commande:")
    label_date.grid(row=1, column=0, padx=10, pady=5, sticky="w")
    entry_date = tk.Entry(frame, width=30)
    entry_date.grid(row=1, column=1, padx=10, pady=5)

    label_client = tk.Label(frame, text="ID Client:")
    label_client.grid(row=2, column=0, padx=10, pady=5, sticky="w")
    entry_client = tk.Entry(frame, width=30)
    entry_client.grid(row=2, column=1, padx=10, pady=5)

    label_medicament = tk.Label(frame, text="ID Médicament:")
    label_medicament.grid(row=3, column=0, padx=10, pady=5, sticky="w")
    entry_medicament = tk.Entry(frame, width=30)
    entry_medicament.grid(row=3, column=1, padx=10, pady=5)

    btn_ajouter = ttk.Button(root, text="Ajouter une commande", command= ajouter_commande(entry_id, entry_date, entry_client, entry_medicament))
    btn_ajouter.pack(pady=10 )

    btn_lister = ttk.Button(root, text="Lister les commandes", command=lister_commandes)
    btn_lister.pack(pady=10)
