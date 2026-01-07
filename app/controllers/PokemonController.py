from flask import render_template, redirect, url_for, request
from app import app
import json
from app.services.PokemonService import PokemonService
from app.controllers.LoginController import reqlogged


ps = PokemonService()

class PokemonController:
	"""
	Classe dédiée au contrôle des accès liés aux Pokémons
	"""

	@app.route('/pokemon/<int:pokedex_id>', methods = ['GET'])
	@reqlogged
	def pokemonView(pokedex_id):
		
		# obtention d'un pokemon par son numéro
		pokemons = ps.getPokemonByNumber(pokedex_id)
		
		metadata = {"title": pokemons[0].name}

		return render_template('pokemon.html', metadata = metadata, pokemons = pokemons)


	@app.route('/pokemon', methods=["POST"])
	@reqlogged
	def pokemonByIndex():
		# utilisez form en tant que dictionnaire. la clé correspond à l'attribut 'name' de la balise HTML
		pokedex_id = int(request.form['index'])
		
		# obtention d'un pokemon par son numéro 
		pokemons = ps.getPokemonByNumber(pokedex_id)
		
		metadata = {}
		if len(pokemons) != 1: 
			metadata["title"] = "results"
		else: 
			metadata["title"] = pokemons[0].name
		
		return render_template('pokemon.html', metadata= metadata, pokemons = pokemons)


	@app.route("/pokemon/type", methods=["GET"])
	@reqlogged
	def pokemonsByType():
		# utilisez args.get pour récupérer les valeurs à partir des parametres GET
		ptype = request.args.get('pokemontype')

		# obtention des pokémons ayant le type demandé
		pokemons_by_type = ps.getPokemonsByType(ptype)

		metadata = {"title": ptype}
		return render_template('pokemon.html', metadata=metadata, pokemons = pokemons_by_type)

