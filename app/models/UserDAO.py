import sqlite3
from app import app
from app.models.User import User
from app.models.UserDAOInterface import UserDAOInterface
import bcrypt

class UserSqliteDAO(UserDAOInterface):
    
    def __init__(self):
        self.databasename = app.root_path + '/database.db'
        self._initTable()

    def _getDbConnection(self):
        conn = sqlite3.connect(self.databasename)
        conn.row_factory = sqlite3.Row
        return conn
    
    def _initTable(self):
        conn = self._getDbConnection()
        conn.execute('''CREATE TABLE IF NOT EXISTS users(
                          id INTEGER PRIMARY KEY, 
                          username TEXT UNIQUE NOT NULL, 
                          password TEXT NOT NULL, 
                          role TEXT NOT NULL DEFAULT 'lecteur')
        ;''')
        conn.commit()
        conn.close()

    def _generatePwdHash(self, password):
            password_bytes = password.encode(encoding='utf-8', errors='strict')
            bcrypt.hashpw(password_bytes, bcrypt.gensalt())
            return password_bytes.decode()
    
        
    
    def create_user(self, username, password, role='lecteur'):
        conn = self._getDbConnection()
        hashed_password = self._generatePwdHash(password) 
        conn.execute('INSERT INTO users (username, password, role) VALUES (:username, :password, :role)',{'username': username, 'password': hashed_password, 'role': role})
        conn.commit()

    def findByUsername(self, username):
        conn = self._getDbConnection()
        conn.execute('SELECT * FROM users WHERE username = :username', username)
        return None
    
    def verifyUser(self, username, password):
        conn = self._getDbConnection()
        conn.execute('SELECT * FROM users WHERE username = :username', username)
        if conn.execute == True:
            return self._generatePwdHash(password).decode(encoding='utf-8', errors='strict')
        password_bytes = password.decode()
        stored_hash_bytes = conn.execute.encode()
        if bcrypt.checkpw(password_bytes, stored_hash_bytes):
            return self.findByUsername(username)
        return None
    
    def findAll(self):
        conn = self._getDbConnection()
        users = conn.execute('SELECT * FROM users').fetchall()
        user_instances = list()
        for user in users:
            user_instances.append(User(dict(user)))
        conn.close()
        return user_instances
    