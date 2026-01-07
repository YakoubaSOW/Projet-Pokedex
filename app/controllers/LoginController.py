from flask import render_template, redirect, url_for, request
# imports nécessaires pour la connexion
from flask import session, flash
from app import app
from app.services.UserService import UserService
from functools import wraps

ps = UserService()

def reqrole(role):
	def wrap(f):
		@wraps(f) # permet de conserver le nom de la fonction, la nouvelle doc et les arguments
		def verifyRole(*args, **kwargs):
			if 'role' in session != role:
				return f.abort(403, *args, **kwargs)
			else:
				return f(*args, **kwargs)
		return verifyRole
	return wrap

def reqlogged(f):
	@wraps(f) # permet de conserver le nom de la fonction, la nouvelle doc et les arguments
	def wrap(*args, **kwargs):
		if 'logged' in session:
			return f(*args, **kwargs)
		else:
			flash('Denied. You need to login.') # message flash
			return redirect(url_for('login'))
	return wrap


class LoginController:

	@app.route('/login', methods=['GET', 'POST'])
	def login():
		msg_error = None
		if request.method == 'POST':
			if request.form['username'] != 'admin' or request.form['password'] != '1234':
				msg_error = 'Invalid Credentials.'
			else:
				# on indique qu'il est connecté
				session["logged"] = True
				# on enregistre le nom de l'utilisateur dans la session, ainsi on peut y accéder dans le template
				session['username'] = request.form['username']
				return redirect(url_for('index'))
		else:
			if session.get("username", "") == "admin":
				return redirect(url_for('index'))
		return render_template('login.html', msg_error=msg_error)


	@app.route('/logout')
	@reqlogged
	def logout():
		session.clear()
		flash('Successfully logged out')
		return redirect(url_for('login'))


	@app.route('/signin', methods=['GET', 'POST'])
	def signin():
		msg_error = None
		if request.method == 'POST':
			username = request.form['username']
			password = request.form['password']
			# ici on devrait vérifier dans la BDD
			if username == '' or password == '':
				msg_error = 'Invalid Credentials.'
			else:
				# on indique qu'il est connecté
				session["logged"] = True
				# on enregistre le nom de l'utilisateur dans la session, ainsi on peut y accéder dans le template
				session['username'] = request.form['username']
				ps.signin(username, password, role='lecteur')
				return redirect(url_for('index'))
		else:
			if session.get("username", "") == "admin":
				return redirect(url_for('index'))
		return render_template('signin.html', msg_error=msg_error)

