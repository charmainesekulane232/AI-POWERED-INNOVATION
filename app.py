from dotenv import load_dotenv
from flask import Flask, jsonify
from flask_jwt_extended import JWTManager, get_jwt_identity
from auth.routes import auth_bp
import os
from flask_jwt_extended import jwt_required,
get_jwt_identity



# Load environment variables
load_dotenv()

app = Flask(__name__)
app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY')
app.config["SQLCHEMY_DATABASE_URL"]=
"sqlite:///homeai.db"
app.config["SQLCHEMY_TRACK_MODIFICATIONS"] = False

# initialize SQLAlchemy
from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy(app)
# jwt SETUP

JWT = JWTManager(app)

# 

#import and register auth routes 
from auth.routes import auth_bp
app.register_blueprint(auth_bp, url_prefix='/auth')
@app.route('/')
def home():
    return jsonify({
        'message': 'Home AI backend is running',
        'status': 'success'
    })
@app.route("/protected", methods =["GET"])
@jwt_required()
def protected():
    current_user = get_jwt_identity()
    return {
        "message": "Access granted",
        "user": current_user
    }

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)