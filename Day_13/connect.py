
from pymongo import MongoClient
from urllib.parse import quote_plus
from getpass import getpass
import certifi

client = None

try:
    username = "pratapjadhav0_db_user"
    password = quote_plus(getpass("Enter MongoDB password: "))

    uri = (
        f"mongodb+srv://{username}:{password}"
        "@cluster0.5m7gm1c.mongodb.net/"
    )

    client = MongoClient(
        uri,
        tlsCAFile=certifi.where(),
        serverSelectionTimeoutMS=15000
    )

    client.admin.command("ping")

    print("MongoDB Connected Successfully!")

except Exception as e:
    print("Connection failed:", e)

finally:
    if client:
        client.close()
