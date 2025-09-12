from flask import Flask
import os
from dotenv import load_dotenv

from routes.tareas import tareas_bp

load_dotenv()

def create_app(): 
    app=Flask(__name__)

    app.register_blueprint(tareas_bp, url_prefix='/tareas')

    return app

app= create_app()

if __name__ == "__main__":

    # Obtenemos el puerto
    port = int(os.getenv("PORT",8080))

    # Corremos la app
    app.run(host="0.0.0.0", port=port, debug=True)

    