from app.models.UserDAO import UserSqliteDAO as UserDAO

class UserService():

    def __init__(self):
        self.pdao = UserDAO()
    
    def getUser(self):
        self.pdao = UserDAO()
        return self.pdao.findAll(self)
    
    
    def signin(self, username, password, role='lecteur'):
        res = self.pdao.create_user(username, password, role)
        return res
    
    
    def login(self, username, password):
        res = self.pdao.verifyUser(username, password)
        return res
    
    def getUserByUsername(self, username):
        res = self.pdao.findByUsername(username)
        return res