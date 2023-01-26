import connexion
import logging
from dotenv import load_dotenv

logging.basicConfig(level=logging.DEBUG)

load_dotenv()

PORT = 8000

app = connexion.App(__name__, specification_dir="./")
app.add_api('swagger.yml')


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=PORT, debug=True)
