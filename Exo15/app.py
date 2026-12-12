# Importation des modules Flask et Flask-MySQL (voir cours ch7)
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


# Route principale pour afficher toutes les personnes (Exo 15)
@app.route('/')
def index():
    # Connexion à la base de données et création du curseur
    conn = mysql.connect()
    cursor = conn.cursor()

    # Exécution de la requête SQL de sélection
    cursor.execute("SELECT * FROM person")
    data = cursor.fetchall()
    cursor.close()

    # Rendu du template index.html avec les données récupérées
    return render_template('index.html', data=data)


# Route pour afficher le formulaire d'ajout (Exo 12)
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')


# Route pour traiter l'insertion d'une personne (Exo 12)
@app.route('/addPerson', methods=["POST"])
def doAddPerson():
    # Récupération des données du formulaire
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    # Connexion à la base de données et création du curseur
    conn = mysql.connect()
    cursor = conn.cursor()

    # Récupérer le max ID pour calculer le prochain ID
    cursor.execute("SELECT MAX(id) FROM person")
    max_ID = cursor.fetchall()[0][0]
    if max_ID is None:
        max_ID = 0
    new_ID = max_ID + 1

    # Exécution de la requête SQL d'insertion
    cursor.execute(
        "INSERT INTO person (id, nom, prenom, points) VALUES (%s, %s, %s, %s)",
        (new_ID, nom, prenom, points)
    )

    # Validation et fermeture du curseur
    conn.commit()
    cursor.close()

    return redirect('/formAdd')


# Route pour afficher le formulaire de mise à jour (Exo 13)
@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')


# Route pour traiter la mise à jour d'une personne (Exo 13)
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

    # Exécution de la requête SQL de mise à jour
    cursor.execute(
        "UPDATE person SET nom = %s, prenom = %s, points = %s WHERE id = %s",
        (nom, prenom, points, id_person)
    )

    # Validation et fermeture du curseur
    conn.commit()
    cursor.close()

    return redirect('/formUpdate')


# Route pour afficher le formulaire de suppression (Exo 14)
@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')


# Route pour traiter la suppression d'une personne (Exo 14)
@app.route('/deletePerson', methods=["POST"])
def deletePerson():
    # Récupération de l'identifiant depuis le formulaire
    id_person = request.form['valId']

    # Connexion à la base de données et création du curseur
    conn = mysql.connect()
    cursor = conn.cursor()

    # Exécution de la requête SQL de suppression
    cursor.execute("DELETE FROM person WHERE id = %s", (id_person,))

    # Validation et fermeture du curseur
    conn.commit()
    cursor.close()

    return redirect('/formDelete')


# Lancement du serveur Flask sur le port 5000
if __name__ == '__main__':
    app.run(debug=True, port=5000)
