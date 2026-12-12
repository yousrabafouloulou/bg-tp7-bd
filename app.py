# Importation des modules Flask, json et Flask-MySQL (voir cours ch7)
import json
from flask import Flask, render_template, request, redirect
from flaskext.mysql import MySQL

# Initialisation de l'application Flask
app = Flask(__name__)

# Création de l'instance MySQL
mysql = MySQL()

# Configuration des paramètres de connexion à la base de données MySQL
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'
app.config['MYSQL_DATABASE_DB'] = 'db_persons'

# Initialisation du connecteur MySQL avec l'application Flask
mysql.init_app(app)


# Route principale : affiche le tableau des personnes et le résumé (Exo 16)
@app.route('/')
def index():
    # Connexion à la base de données et création du curseur
    conn = mysql.connect()
    cursor = conn.cursor()

    # Récupération de toutes les personnes de la table person
    cursor.execute("SELECT id, nom, prenom, points FROM person")
    data = cursor.fetchall()
    cursor.close()

    # Calcul du nombre de lignes et du total des points
    nb_lignes = len(data)
    total_points = sum(row[3] for row in data if row[3] is not None)

    return render_template('index.html', data=data, nb_lignes=nb_lignes, total_points=total_points)


# Route pour afficher le formulaire d'ajout (Exo 16)
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')


# Route pour traiter l'ajout d'une personne et rediriger vers l'accueil (Exo 16)
@app.route('/addPerson', methods=["POST"])
def doAddPerson():
    # Récupération des données du formulaire
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    # Connexion à la base de données et création du curseur
    conn = mysql.connect()
    cursor = conn.cursor()

    # Récupération du max ID pour générer le nouvel ID
    cursor.execute("SELECT MAX(id) FROM person")
    max_ID = cursor.fetchall()[0][0]
    if max_ID is None:
        max_ID = 0
    new_ID = max_ID + 1

    # Insertion de la nouvelle personne
    cursor.execute(
        "INSERT INTO person (id, nom, prenom, points) VALUES (%s, %s, %s, %s)",
        (new_ID, nom, prenom, points)
    )

    # Validation et fermeture du curseur
    conn.commit()
    cursor.close()

    # Redirection vers la page d'accueil
    return redirect('/')


# Route pour afficher le formulaire de mise à jour (Exo 16)
@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')


# Route pour traiter la mise à jour d'une personne et rediriger vers l'accueil (Exo 16)
@app.route('/updatePerson', methods=["POST"])
def doUpdatePerson():
    # Récupération des données du formulaire
    id_person = request.form['valId']
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    # Connexion à la base de données et création du curseur
    conn = mysql.connect()
    cursor = conn.cursor()

    # Mise à jour de la personne ciblée par son id
    cursor.execute(
        "UPDATE person SET nom = %s, prenom = %s, points = %s WHERE id = %s",
        (nom, prenom, points, id_person)
    )

    # Validation et fermeture du curseur
    conn.commit()
    cursor.close()

    # Redirection vers la page d'accueil
    return redirect('/')


# Route pour afficher le formulaire de suppression (Exo 16)
@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')


# Route pour traiter la suppression d'une personne et rediriger vers l'accueil (Exo 16)
@app.route('/deletePerson', methods=["POST"])
def deletePerson():
    # Récupération de l'id depuis le formulaire
    id_person = request.form['valId']

    # Connexion à la base de données et création du curseur
    conn = mysql.connect()
    cursor = conn.cursor()

    # Suppression de la personne ciblée par son id
    cursor.execute("DELETE FROM person WHERE id = %s", (id_person,))

    # Validation et fermeture du curseur
    conn.commit()
    cursor.close()

    # Redirection vers la page d'accueil
    return redirect('/')


# Route pour afficher les données de la table au format JSON (Exo 16)
@app.route('/dataJson')
def dataJson():
    # Connexion à la base de données et création du curseur
    conn = mysql.connect()
    cursor = conn.cursor()

    # Récupération de toutes les personnes
    cursor.execute("SELECT id, nom, prenom, points FROM person")
    rows = cursor.fetchall()
    cursor.close()

    # Conversion des tuples en liste de dictionnaires pour le format JSON
    persons_list = [
        {"id": row[0], "nom": row[1], "prenom": row[2], "points": row[3]}
        for row in rows
    ]
    json_data = json.dumps(persons_list, indent=4, ensure_ascii=False)

    return render_template('dataJson.html', json_data=json_data)


# Lancement du serveur Flask sur le port 5000
if __name__ == '__main__':
    app.run(debug=True, port=5000)
