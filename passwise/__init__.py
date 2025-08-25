from flask import Flask
from flask_sqlalchemy import SQLAlchemy

#initialize app
app = Flask(__name__)

#initialize database
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///passwise.db"
db = SQLAlchemy(app)



#import passwise.routes
from passwise import routes