Bank Management System (MySQL version)
-------------------------------------
Files in this package:
- app.py
- templates/index.html
- static/style.css

Requirements:
- Python 3.8+
- pip install flask mysql-connector-python
- MySQL server running on localhost

How to run:
1) Ensure MySQL is running.
2) This project will attempt to create the database 'bankdb' automatically.
3) From terminal:
   cd MINIDBMS_mysql
   python app.py
4) Open browser at http://127.0.0.1:5000

MySQL connection details used (embedded in app.py):
host=localhost
user=root
password=ranjana

If your MySQL uses a different username/password, edit app.py and change DB_CONFIG accordingly.
