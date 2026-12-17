from flask import Flask, jsonify

APP_VERSION = "0.1.0"

def create_app():
    app = Flask(__name__)

    @app.get("/")
    def home():
        return jsonify({"message": "Welcome to CampusFix Masters"})

    @app.get("/health")
    def health():
        return jsonify({
            "status": "OK",
            "version": APP_VERSION
        }), 200

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
