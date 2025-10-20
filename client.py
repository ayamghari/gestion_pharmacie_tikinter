import tkinter as tk
from tkinter import ttk, messagebox, Toplevel
import xml.etree.ElementTree as ET



# Fonction pour ajouter un client
def ajouter_client(entry_id, entry_nom, entry_num):
    id_client = entry_id.get()
    nom_client = entry_nom.get()
    num_telephone = entry_num.get()

    if not id_client or not nom_client or not num_telephone:
        messagebox.showwarning("Avertissement", "Tous les champs doivent être remplis.")
        return

    try:
        # Vérification si le fichier XML existe et chargement
        try:
            tree = ET.parse("pharmacie.xml")
            root = tree.getroot()
        except FileNotFoundError:
            root = ET.Element("pharmacie")

        # Recherche de la section Clients
        clients = root.find("Clients")
        if clients is None:
            clients = ET.SubElement(root, "Clients")

        # Vérification si l'ID client existe déjà
        for client in clients.findall("Client"):
            if client.get("ID_client") == id_client:
                messagebox.showwarning("Avertissement", f"  le client avec L'ID {id_client} existe déjà.")
                return

        # Ajouter un nouveau client
        client = ET.SubElement(clients, "Client", ID_client=id_client)
        ET.SubElement(client, "nom_client").text = nom_client
        ET.SubElement(client, "num_telephone").text = num_telephone

        # Sauvegarde du fichier XML
        tree = ET.ElementTree(root)
        tree.write("pharmacie.xml", encoding="utf-8", xml_declaration=True)

        messagebox.showinfo("Succès", "Le client a été ajouté avec succès.")

        # Effacer les champs de saisie
        entry_id.delete(0, tk.END)
        entry_nom.delete(0, tk.END)
        entry_num.delete(0, tk.END)

    except Exception as e:
        messagebox.showerror("Erreur", f"Une erreur est survenue : {e}")



# Fonction pour supprimer un client
def supprimer_client(treeview):
    try:
        # Vérifier si un client est sélectionné
        selected_item = treeview.selection()
        if not selected_item:
            messagebox.showwarning("Avertissement", "Veuillez sélectionner un client  pour le supprimer")
            return

        # Obtenir l'ID du client sélectionné
        id_client = treeview.item(selected_item[0], "values")[0]

        # Charger et modifier le fichier XML
        tree = ET.parse("pharmacie.xml")
        root = tree.getroot()

        # Rechercher et supprimer le client dans la section <Clients>
        clients = root.find("Clients")
        if clients is None:
            messagebox.showwarning("Avertissement", "Il n'y a pas des clients dans le fichier.")
            return

        client_found = False
        for client in clients.findall("Client"):
            if client.get("ID_client") == id_client:
                clients.remove(client)
                client_found = True
                break

        if not client_found:
            messagebox.showwarning("Avertissement", "Client introuvable dans le fichier XML.")
            return

        # Rechercher et supprimer les commandes associées au client dans la section <Commandes>
        commandes = root.find("Commandes")
        if commandes is not None:
            commandes_to_remove = [
                commande for commande in commandes.findall("Commande")
                if commande.find("ID_client").text == id_client
            ]
            for commande in commandes_to_remove:
                commandes.remove(commande)

        # Sauvegarder les modifications dans le fichier XML
        tree.write("pharmacie.xml", encoding="utf-8", xml_declaration=True)

        # Supprimer l'élément de la vue et afficher un message de succès
        treeview.delete(selected_item)
        messagebox.showinfo("Succès", f" le Client avec l'id  {id_client} et ses commandes associées ont été supprimés avec succès.")

    except Exception as e:
        messagebox.showerror("Erreur", f"Une erreur est survenue : {e}")



# Fonction pour modifier un client
def modifier_client(treeview):
    try:
        selected_item = treeview.selection()
        if not selected_item:
            messagebox.showwarning("Avertissement", "Veuillez sélectionner un client.")
            return

        # Obtenir les données du client sélectionné
        id_client = treeview.item(selected_item[0], "values")[0]
        tree = ET.parse("pharmacie.xml")
        root = tree.getroot()
        client = next((c for c in root.findall("Clients/Client") if c.get("ID_client") == id_client), None)

        if not client:
            messagebox.showerror("Erreur", "Client introuvable dans le fichier XML.")
            return

        # Fenêtre pour modifier les informations
        modif_window = Toplevel()
        modif_window.title("Modifier un Client")
        modif_window.geometry("300x300")

        tk.Label(modif_window, text="Nom Client:").pack(pady=5)
        entry_modif_nom = tk.Entry(modif_window)
        entry_modif_nom.pack(pady=5)
        entry_modif_nom.insert(0, client.find("nom_client").text)

        tk.Label(modif_window, text="Num Téléphone:").pack(pady=5)
        entry_modif_num = tk.Entry(modif_window)
        entry_modif_num.pack(pady=5)
        entry_modif_num.insert(0, client.find("num_telephone").text)

        def sauvegarder_modifications():
            client.find("nom_client").text = entry_modif_nom.get()
            client.find("num_telephone").text = entry_modif_num.get()
            tree.write("pharmacie.xml", encoding="utf-8", xml_declaration=True)
            messagebox.showinfo("Succès", " le Client est modifié avec succès.")
            treeview.item(selected_item, values=(id_client, entry_modif_nom.get(), entry_modif_num.get()))
            modif_window.destroy()

        ttk.Button(modif_window, text="Sauvegarder", command=sauvegarder_modifications).pack(pady=10)

    except Exception as e:
        messagebox.showerror("Erreur", f"Une erreur est survenue : {e}")


# Fonction pour lister les clients
def lister_clients():
    try:
        tree = ET.parse("pharmacie.xml")
        root = tree.getroot()

        list_window = Toplevel()
        list_window.title("Liste des Clients")
        list_window.geometry("600x400")

        title_label = tk.Label(list_window, text="Liste des Clients", font=("Arial", 16, "bold"))
        title_label.pack(pady=10)

        treeview_frame = tk.Frame(list_window)
        treeview_frame.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        treeview = ttk.Treeview(treeview_frame, columns=("ID_client", "nom_client", "num_telephone"), show="headings")
        treeview.heading("ID_client", text="ID Client")
        treeview.heading("nom_client", text="Nom Client")
        treeview.heading("num_telephone", text="Num Téléphone")

        treeview.column("ID_client", width=100, anchor="center")
        treeview.column("nom_client", width=200, anchor="center")
        treeview.column("num_telephone", width=150, anchor="center")
        treeview.pack(pady=10, fill=tk.BOTH, expand=True)

        for client in root.findall("Clients/Client"):
            id_client = client.get("ID_client")
            nom_client = client.find("nom_client").text if client.find("nom_client") is not None else "Inconnu"
            num_telephone = client.find("num_telephone").text if client.find("num_telephone") is not None else "Inconnu"
            treeview.insert("", "end", values=(id_client, nom_client, num_telephone))

        btn_modifier = ttk.Button(list_window, text="Modifier", command=lambda: modifier_client(treeview))
        btn_modifier.pack(side=tk.LEFT, padx=10, pady=20)

        btn_supprimer = ttk.Button(list_window, text="Supprimer", command=lambda: supprimer_client(treeview))
        btn_supprimer.pack(side=tk.LEFT, padx=10, pady=20)

    except FileNotFoundError:
        messagebox.showerror("Erreur", "Le fichier 'pharmacie.xml' est introuvable.")
    except Exception as e:
        messagebox.showerror("Erreur", f"Une erreur est survenue : {e}")


# Fonction pour afficher la gestion des clients
def afficher_gestion_clients():
    root = Toplevel()
    root.title("Gestion des Clients")
    root.geometry("500x300")

    frame = tk.Frame(root)
    frame.pack(pady=20)

    label_id = tk.Label(frame, text="ID Client:")
    label_id.grid(row=0, column=0, padx=10, pady=5, sticky="w")
    entry_id = tk.Entry(frame, width=30)
    entry_id.grid(row=0, column=1, padx=10, pady=5)

    label_nom = tk.Label(frame, text="Nom Client:")
    label_nom.grid(row=1, column=0, padx=10, pady=5, sticky="w")
    entry_nom = tk.Entry(frame, width=30)
    entry_nom.grid(row=1, column=1, padx=10, pady=5)

    label_num = tk.Label(frame, text="Num Téléphone:")
    label_num.grid(row=2, column=0, padx=10, pady=5, sticky="w")
    entry_num = tk.Entry(frame, width=30)
    entry_num.grid(row=2, column=1, padx=10, pady=5)

    btn_ajouter = ttk.Button(root, text="Ajouter un client", command=lambda: ajouter_client(entry_id, entry_nom, entry_num))
    btn_ajouter.pack(pady=10)

    btn_lister = ttk.Button(root, text="Lister les clients", command=lister_clients)
    btn_lister.pack(pady=10)



