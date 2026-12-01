from flask import Flask, render_template, request, jsonify
from database import collection
from pymongo.errors import DuplicateKeyError
import re

app = Flask(__name__)

# Create a unique index for email
collection.create_index("email", unique=True)


@app.route("/")
def home():
    total_records = collection.count_documents({})
    return render_template("index.html", total_records=total_records)


@app.route("/add_record", methods=["POST"])
def add_record():
    data = request.get_json()

    name = data.get("name", "").strip()
    email = data.get("email", "").strip().lower()
    phone = data.get("phone", "").strip()

    # Validate empty fields
    if not name or not email or not phone:
        return jsonify({
            "status": "error",
            "message": "All fields are required."
        }), 400

    # Validate email
    if not re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", email):
        return jsonify({
            "status": "error",
            "message": "Please enter a valid email address."
        }), 400

    # Validate phone number
    if not phone.isdigit() or len(phone) != 10:
        return jsonify({
            "status": "error",
            "message": "Enter a valid 10-digit phone number."
        }), 400

    # Check for existing email
    existing_record = collection.find_one({"email": email})

    if existing_record:
        return jsonify({
            "status": "duplicate",
            "message": "Duplicate record detected! This email already exists."
        }), 409

    # Insert unique record
    try:
        collection.insert_one({
            "name": name,
            "email": email,
            "phone": phone
        })

        return jsonify({
            "status": "success",
            "message": "Record added successfully!"
        }), 201

    except DuplicateKeyError:
        return jsonify({
            "status": "duplicate",
            "message": "Duplicate record detected!"
        }), 409


@app.route("/records")
def get_records():
    records = list(collection.find({}, {"_id": 0}))
    return jsonify(records)


if __name__ == "__main__":
    app.run(debug=True)