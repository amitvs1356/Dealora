from .api.blueprint import bp as compare_bp

def register(app):
    # mount under root paths:
    app.register_blueprint(compare_bp)
