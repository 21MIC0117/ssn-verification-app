# SSN Verification App

This is a mockup Flask web application for verifying Social Security Numbers (SSNs) against stored employee records. It includes a frontend form, backend API, and SQLite database.

## Features
- Enter name and SSN via web form
- Verify SSN-name match against database
- Simple UI with HTML/CSS/JavaScript
- Backend built with Flask
- SQLite database for storing employee records

## Sample Data
| Name           | SSN         |
|----------------|-------------|
| Alice Johnson  | 123-45-6789 |
| Bob Smith      | 987-65-4321 |
| Charlie Brown  | 555-55-5555 |

## Local Setup
1. Clone the repository:
   git clone https://github.com/your-username/ssn-verification-app.git
2. Navigate to the project folder:
   cd ssn-verification-app
3. Create and activate a virtual environment:
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
4. Install dependencies:
   pip install -r requirements.txt
5. Run the app:
   python app.py
6. Open your browser and go to http://127.0.0.1:5000

## Azure Deployment
1. Create a new Web App in Azure Portal
2. Choose Python as the runtime stack
3. Connect your GitHub repository via Deployment Center
4. Set the startup command:
   gunicorn --bind=0.0.0.0 --timeout 600 app:app
5. Your app will be live at the Azure Web App URL
