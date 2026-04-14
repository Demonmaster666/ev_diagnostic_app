from flask import Flask
from routes.auth_routes import auth_bp
from routes.admin_routes import admin_bp
from routes.technician_routes import tech_bp
from routes.customer_routes import customer_bp

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your_secret_key'

# Register Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(admin_bp, url_prefix='/admin')
app.register_blueprint(tech_bp, url_prefix='/technician')
app.register_blueprint(customer_bp, url_prefix='/customer')

if __name__ == '__main__':
    app.run(debug=True)