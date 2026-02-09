from flask_app.models import UserModel , AdminModel
from flask_jwt_extended import create_access_token

class UserServices:
    
    def create_user(self, data):
        existing_user = UserModel.query.filter_by(email=data['email']).first()
        if existing_user:
            return {"message":"User is already registered"}, 400
        
        user= UserModel(
            first_name= data['first_name'],
            last_name = data['last_name'],
            email= data['email'],
            mobile_no= data['mobile_no']
        )
        user.set_password(data['password'])
        user.save()
        return {"message":"User created successfully", "user":user.to_dict()}, 201
    
    
    
    def login_user(self, data):
        user = UserModel.query.filter_by(email=data['email']).first()
        
        if not user:
            return {"message":"User does not exit"}, 400
        
        if user and user.check_password(data['password']):
            token = create_access_token(identity=str(user.id))
            return{"message":"User logged in successfully", "token":token, "user_info":user.to_dict()}, 200
        
    def get_user(self, user_id):
        user  =  UserModel.query.get(user_id)
        if user:
           return {"user":user.to_dict()}, 200
        return {"message":"User does not exist"}, 400
    
    def delete_user(self, user_id):
        user  =  UserModel.query.get(user_id)
        if user:
           user.delete()
           return {"message":"User deleted successfully"}, 200
        return {"message":"User does not exist"}, 400
    
    
    
    
    
class AdminService:
    
    
    def create_admin(self, data):
        existing_admin = AdminModel.query.filter_by(email=data['email']).first()
        if existing_admin:
            return {"message":"Admin  is already registered"}, 400
        
        admin=AdminModel(
            first_name= data['first_name'],
            last_name = data['last_name'],
            email= data['email'],
            mobile_no= data['mobile_no']
        )
        admin.set_password(data['password'])
        admin.save()
        
        return {"message":"Admin created successfully"}
    
    