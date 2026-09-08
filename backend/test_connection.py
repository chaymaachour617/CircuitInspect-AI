from sqlalchemy import text

from app.database.database import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT version();"))

        print("===================================")
        print("Connexion PostgreSQL réussie !")
        print("===================================")

        for row in result:
            print(row[0])

except Exception as e:
    print("Erreur de connexion :")
    print(e)