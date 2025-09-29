from flask import Flask
from flasgger import Swagger

from infrastructure.persistence.sqlalchemy.models.author import map_author_table
from presentation.controllers.rest.author import author_blueprint

app = Flask(__name__)

app.register_blueprint(author_blueprint, url_prefix="/api")

app.config['SWAGGER'] = {
    'title': 'My API',
    'uiversion': 3,
    'specs_route': '/api/docs/',
    'info': {
        'title': 'My API',
        'description': 'API for user management',
        'version': '1.0.0',
        'contact': {
            'name': 'API Support',
            'email': 'support@example.com'
        }
    }
}

Swagger(app)


if __name__ == "__main__":
    map_author_table()
    app.run(
        host="0.0.0.0",
        port=8080,
        threaded=True,
        debug=True
    )