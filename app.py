from flask import Flask, request, jsonify
from ComplaintSeviceImpl import ComplaintServiceImpl
from ai import generate_complaint_help

app = Flask(__name__)
service = ComplaintServiceImpl()

#  Load dummy data 
def load_dummy():
    try:
        service.add_complaint({
            "name": "John",
            "product": "Mobile",
            "issue": "Battery issue"
        })
    except:
        pass

with app.app_context():
    load_dummy()

# CREATE
@app.route('/complaint', methods=['POST'])
def create():
    data = request.json
    if not data:
        return jsonify({"error": "Invalid input"}), 400

    service.add_complaint(data)
    return jsonify({"message": "Complaint added"})


# READ
@app.route('/complaints', methods=['GET'])
def get_all():
    data = service.get_all_complaints()
    return jsonify(data)


# UPDATE
@app.route('/complaint/<int:id>', methods=['PUT'])
def update(id):
    status = request.json.get('status')
    service.update_status(id, status)
    return jsonify({"message": "Updated"})


# DELETE
@app.route('/complaint/<int:id>', methods=['DELETE'])
def delete(id):
    service.delete_complaint(id)
    return jsonify({"message": "Deleted"})


# AI HELP
@app.route('/ai-help/<product>', methods=['GET'])
def ai_help(product):
    result = generate_complaint_help(product)
    return jsonify({"ai_suggestion": result})


if __name__ == "__main__":
    app.run(debug=True)