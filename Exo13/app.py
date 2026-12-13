from flask import Flask, render_template, request, redirect
from flaskext.mysql import MySQL

app = Flask(__name__)

# configuration de la base de données MySQL
mysql = MySQL()
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'
app.config['MYSQL_DATABASE_DB'] = 'db_persons'
mysql.init_app(app)

# route pour afficher le formulaire d'ajout
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')

# route pour insérer une personne
@app.route('/addPerson', methods=["POST"])
def doAddPerson():
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    conn = mysql.connect()
    cursor = conn.cursor()

    # calculer le nouvel id
    cursor.execute("SELECT MAX(id) FROM person")
    max_ID = cursor.fetchall()[0][0]
    if max_ID is None:
        max_ID = 0
    new_ID = max_ID + 1

    cursor.execute("INSERT INTO person VALUES (%s, %s, %s, %s)", (new_ID, nom, prenom, points))
    conn.commit()
    cursor.close()

    return redirect('/formAdd')

# route pour afficher le formulaire de mise à jour
@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')

# route pour modifier une personne dans la table
@app.route('/updatePerson', methods=["POST"])
def doUpdatePerson():
    # récupérer les valeurs du formulaire
    id = request.form['valId']
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    # connexion à MySQL
    conn = mysql.connect()
    cursor = conn.cursor()

    # mettre à jour la ligne correspondante à l'id
    cursor.execute("UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s", (nom, prenom, points, id))
    conn.commit()
    cursor.close()

    # revenir au formulaire de modification
    return redirect('/formUpdate')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
