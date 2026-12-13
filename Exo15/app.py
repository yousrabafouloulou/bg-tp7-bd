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

# route principale pour afficher toutes les personnes
@app.route('/')
def index():
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM person")
    data = cursor.fetchall()
    cursor.close()
    return render_template('index.html', data=data)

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

# route pour modifier une personne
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

    return redirect('/formUpdate')

# route pour afficher le formulaire de suppression
@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')

# route pour supprimer une personne
@app.route('/deletePerson', methods=["POST"])
def deletePerson():
    id = request.form['valId']

    conn = mysql.connect()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM person WHERE id=%s", (id,))
    conn.commit()
    cursor.close()

    return redirect('/formDelete')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
