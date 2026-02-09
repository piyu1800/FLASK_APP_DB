from .controller import UserController, UserLoginController, AdminController, AdminLoginController
from flask_app import api

# Register the resource
api.add_resource(UserController, '/api/user')
api.add_resource(UserLoginController, '/api/login')
api.add_resource(AdminController, '/api/admin')
api.add_resource(AdminLoginController, '/api/admin/login')

