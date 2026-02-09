from flask_app import db
from werkzeug.security import generate_password_hash , check_password_hash

class UserModel(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(500))
    mobile_no = db.Column(db.String(10), unique=True, nullable=False)

    
    
    def save(self):
        db.session.add(self)
        db.session.commit()
    def temp_save(self):
        db.session.add(self)
        db.session.flush()
        
    def delete(self):
        db.session.delete(self)
        db.session.commit()
        
    def set_password(self, raw_password):
        self.password = generate_password_hash(raw_password)
        
    def check_password(self, raw_password):
        return check_password_hash(self.password, raw_password)
    
    
    def to_dict(self):
        return {
            "id":self.id,
            "first_name":self.first_name,
            "last_name":self.last_name,
            "email":self.email,
            "mobile_no":self.mobile_no
        }
        
        
class AdminModel(db.Model):
    __tablename__ = 'admin'
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(50), unique=True, nullable=False)
    password = db.Column(db.String(500))
    mobile_no = db.Column(db.String(10), unique=True, nullable=False)

    
    
    def save(self):
        db.session.add(self)
        db.session.commit()
    def temp_save(self):
        db.session.add(self)
        db.session.flush()
        
    def delete(self):
        db.session.delete(self)
        db.session.commit()
        
    def set_password(self, raw_password):
        self.password = generate_password_hash(raw_password)
        
    def check_password(self, raw_password):
        return check_password_hash(self.password, raw_password)
    
    
    def to_dict(self):
        return {
            "id":self.id,
            "first_name":self.first_name,
            "last_name":self.last_name,
            "email":self.email,
            "mobile_no":self.mobile_no
        }