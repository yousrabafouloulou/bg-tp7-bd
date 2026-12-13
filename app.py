import json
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

# page d'accueil : afficher le tableau et le total des points
@app.route('/')
def index():
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nom, prenom, points FROM person")
    data = cursor.fetchall()
    cursor.close()

    nb_lignes = len(data)
    total_points = 0
    for row in data:
        if row[3] is not None:
            total_points += row[3]

    return render_template('index.html', data=data, nb_lignes=nb_lignes, total_points=total_points)

# afficher le formulaire d'ajout
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')

# ajouter une personne dans la base de données
@app.route('/addPerson', methods=["POST"])
def doAddPerson():
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    conn = mysql.connect()
    cursor = conn.cursor()

    cursor.execute("SELECT MAX(id) FROM person")
    max_ID = cursor.fetchall()[0][0]
    if max_ID is None:
        max_ID = 0
    new_ID = max_ID + 1

    cursor.execute("INSERT INTO person VALUES (%s, %s, %s, %s)", (new_ID, nom, prenom, points))
    conn.commit()
    cursor.close()

    return redirect('/')

# afficher le formulaire de modification
@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')

# modifier une personne dans la base de données
@app.route('/updatePerson', methods=["POST"])
def doUpdatePerson():
    id = request.form['valId']
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']

    conn = mysql.connect()
    cursor = conn.cursor()

    cursor.execute("UPDATE person SET nom=%s, prenom=%s, points=%s WHERE id=%s", (nom, prenom, points, id))
    conn.commit()
    cursor.close()

    return redirect('/')

# afficher le formulaire de suppression
@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')

# supprimer une personne de la base de données
@app.route('/deletePerson', methods=["POST"])
def deletePerson():
    id = request.form['valId']

    conn = mysql.connect()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM person WHERE id=%s", (id,))
    conn.commit()
    cursor.close()

    return redirect('/')

# afficher les données au format JSON
@app.route('/dataJson')
def dataJson():
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT id, nom, prenom, points FROM person")
    rows = cursor.fetchall()
    cursor.close()

    liste = []
    for row in rows:
        liste.append({"id": row[0], "nom": row[1], "prenom": row[2], "points": row[3]})

    json_data = json.dumps(liste, indent=4, ensure_ascii=False)
    return render_template('dataJson.html', json_data=json_data)

if __name__ == '__main__':
    app.run(debug=True, port=5000)
