from flask import request
from flask_app.services import UserServices, AdminService
from flask_restful import Resource 
from flask_jwt_extended import jwt_required , get_jwt_identity
class UserController(Resource):
    
    def post(self):
        data = request.get_json()
        print("data", data)
        services =  UserServices()
        return services.create_user(data)
    
    
    @jwt_required()
    def get(self):
        user_id = get_jwt_identity()
        services = UserServices()
        return services.get_user(user_id)
    
    @jwt_required()
    def delete(self):
        user_id = get_jwt_identity()
        services = UserServices()
        return services.delete_user(user_id)
            
            
    

class UserLoginController(Resource):
    
    def post(self):
        data= request.get_json()
        
        services = UserServices()
        return services.login_user(data)
        
        
class AdminController(Resource):
    
    
    def post(self):
        data = request.get_json()
        services =  AdminService()
        return services.create_admin(data)
    
    
class AdminLoginController(Resource):
    
    def post(self):
        data= request.get_json()
        
        services = AdminService()
        return services.login_admin(data)