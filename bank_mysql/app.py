from flask import Flask, render_template, request, redirect
import mysql.connector
import sys

app = Flask(__name__)

DB_NAME = "bankdb"
DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "ranjana"   # <-- your provided MySQL password
}

def ensure_database():
    # connect without database to create DB if not exists
    try:
        cnx = mysql.connector.connect(**DB_CONFIG)
        cursor = cnx.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_NAME}")
        cnx.commit()
        cursor.close()
        cnx.close()
    except Exception as e:
        print("ERROR: cannot create or access database. Details:", e)
        sys.exit(1)

ensure_database()

# now connect to the database
DB_CONFIG_WITH_DB = DB_CONFIG.copy()
DB_CONFIG_WITH_DB["database"] = DB_NAME
mydb = mysql.connector.connect(**DB_CONFIG_WITH_DB)

# create table if not exists
cur = mydb.cursor()
cur.execute("""
CREATE TABLE IF NOT EXISTS customers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    balance FLOAT
)
""")
mydb.commit()

@app.route('/')
def home():
    cur = mydb.cursor()
    cur.execute("SELECT * FROM customers")
    data = cur.fetchall()
    return render_template('index.html', customers=data)

@app.route('/add', methods=['POST'])
def add():
    name = request.form.get('name')
    email = request.form.get('email')
    balance = request.form.get('balance') or 0
    try:
        balance = float(balance)
    except:
        balance = 0.0
    cur = mydb.cursor()
    cur.execute("INSERT INTO customers (name, email, balance) VALUES (%s, %s, %s)",
                (name, email, balance))
    mydb.commit()
    return redirect('/')

@app.route('/delete/<int:id>')
def delete(id):
    cur = mydb.cursor()
    cur.execute("DELETE FROM customers WHERE id=%s", (id,))
    mydb.commit()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
