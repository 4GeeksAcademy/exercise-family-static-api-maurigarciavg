"""
This module takes care of starting the API Server, Loading the DB and Adding the endpoints
"""
import os
from flask import Flask, request, jsonify, url_for
from flask_cors import CORS
from utils import APIException, generate_sitemap
from datastructures import FamilyStructure
# from models import Person


app = Flask(__name__)
app.url_map.strict_slashes = False
CORS(app)

# Create the jackson family object
jackson_family = FamilyStructure("Jackson")


# Handle/serialize errors like a JSON object
@app.errorhandler(APIException)
def handle_invalid_usage(error):
    return jsonify(error.to_dict()), error.status_code


# Generate sitemap with all your endpoints
@app.route('/')
def sitemap():
    return generate_sitemap(app)


@app.route('/members', methods=['GET'])
def handle_hello():
    members = jackson_family.get_all_members()
    return jsonify(members), 200

@app.route('/members/<int:member_id>', methods=['GET'])
def get_single_member(member_id):
    member = jackson_family.get_member(member_id)
    return jsonify(member), 200

@app.route('/members/<int:member_id>', methods=['DELETE'])
def delete_single_member(member_id):
    result = jackson_family.delete_member(member_id)
    if result == True:
        return jsonify({"done": True}), 200
    else: 
        return jsonify({"msg": "Miembro no encontrado"}), 404
    
@app.route('/members', methods=['POST'])
def add_new_member():
    new_member = request.get_json()
    if not new_member:
        return jsonify("error"), 400
    added_member = jackson_family.add_member(new_member)
    return jsonify(added_member), 200

if __name__ == '__main__':
    PORT = int(os.environ.get('PORT', 3000))
    app.run(host='0.0.0.0', port=PORT, debug=True)
