from flask import Flask

def create_app():
    app = Flask(__name__)

    # Set this to the published portfolio URL when GitHub Pages is ready.
    app.config["PORTFOLIO_BASE_URL"] = "https://faaria16.github.io/the-media-atlas"

    from app.routes import main
    app.register_blueprint(main)

    return app

