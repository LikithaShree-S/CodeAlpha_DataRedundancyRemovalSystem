Data Redundancy Removal System

Project Description

The Data Redundancy Removal System is a web application developed using Python, Flask, and MongoDB. It identifies duplicate records, validates new data, and prevents duplicate entries from being stored in the database.

Features

- Add new records.
- Validate name, email, and phone number.
- Detect duplicate email addresses.
- Prevent duplicate records.
- Store unique records in MongoDB Atlas.
- Display all stored records.
- Count total unique records.
- Dark-themed user interface.

Technologies Used

- Python
- Flask
- MongoDB Atlas
- PyMongo
- HTML
- CSS
- JavaScript

How to Run the Project

1. Clone this repository.

2. Install the required packages:
   
   "pip install -r requirements.txt"

3. Create a ".env" file and add your MongoDB connection details:
   
   "MONGO_URI=your_mongodb_connection_string"
   
   "DATABASE_NAME=CodeAlphaDB"

4. Run the application:
   
   "python app.py"

5. Open "http://127.0.0.1:5000" in your browser.

Project Objective

To maintain database accuracy and efficiency by identifying and preventing redundant data entries.