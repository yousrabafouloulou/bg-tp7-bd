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


# Route pour afficher le formulaire d'ajout (Exo 12)
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')


# Route pour traiter l'insertion d'une personne dans la base de données (Exo 12)
@app.route('/addPerson', methods=["POST"])
def doAddPerson():
    # Récupération des données du formulaire
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    # Se connecter à la base de données
    conn = mysql.connect()
    # On crée un curseur
    cursor = conn.cursor()

    # Récupérer le max ID pour calculer le prochain ID
    cursor.execute("SELECT MAX(id) FROM person")
    max_ID = cursor.fetchall()[0][0]
    if max_ID is None:
        max_ID = 0
    new_ID = max_ID + 1

    # On exécute la requête SQL d'insertion
    cursor.execute(
        "INSERT INTO person (id, nom, prenom, points) VALUES (%s, %s, %s, %s)",
        (new_ID, nom, prenom, points)
    )

    # On confirme notre requête
    conn.commit()
    cursor.close()

    # Redirection vers la route /formAdd
    return redirect('/formAdd')


# Lancement du serveur Flask sur le port 5000
if __name__ == '__main__':
    app.run(debug=True, port=5000)
