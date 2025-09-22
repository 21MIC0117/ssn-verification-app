
# SSN Verification App Deployment Instructions

## Local Testing
1. Navigate to the project directory:
   cd ssn_verification_app

2. Create a virtual environment and activate it:
   python -m venv venv
   source venv/bin/activate  # On Windows use venv\Scripts\activate

3. Install dependencies:
   pip install -r requirements.txt

4. Run the app:
   python app.py

5. Open your browser and go to http://127.0.0.1:5000

## Deploying to Azure App Service
1. Zip the entire `ssn_verification_app` folder.

2. Go to Azure Portal and create a new Web App.

3. Choose Python as the runtime stack.

4. Deploy the zip file using Azure App Service Deployment Center or FTP.

5. Ensure the startup command is:
   gunicorn --bind=0.0.0.0 --timeout 600 app:app

6. Your app will be live at the Azure Web App URL.
