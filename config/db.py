from flask_mysqldb import MySQL
import os
from dotenv import load_dotenv

#cargar de punto env las variables de entorno
load_dotenv()

mySQL = MySQL()

def init_db(app):

    app.config['MYSQL_HOST']= os.getenv("DB_HOST")
    app.config['MYSQL_USER']= os.getenv("DB_USER")
    app.config['MYSQL_PASSWORD']= os.getenv("DB_PASSWORD")
    app.config['MYSQL_DB']= os.getenv("DB_NAME")
    app.config['MYSQL_PORT']= int(os.getenv("DB_PORT"))

    mySQL.init_app(app)

try:
        
Connection = mySQL.connection

return Connection.

except Exception as e:
raise RuntimeError(f"error al conectar a la base de datos: {e}")


