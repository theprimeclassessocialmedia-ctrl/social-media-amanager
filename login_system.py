import gspread
from oauth2client.service_account import ServiceAccountCredentials
from oauth2client.service_account import ServiceAccountCredentials
import hashlib
import json
import os
from datetime import datetime

class LoginSystem:
    def __init__(self, credentials_file='credentials.json', spreadsheet_id='1fjb_G4xnIAcDUbdUoM9uB2ijfWafvmjvTkSUKq9dWJo'):
        """
        Initialize the Login System with Google Sheets integration
        
        Args:
            credentials_file (str): Path to Google Sheets API credentials file
            spreadsheet_id (str): ID of the Google Sheet to use as database
        """
        self.credentials_file = credentials_file
        self.spreadsheet_id = spreadsheet_id
        self.sheet = None
        self._initialize_sheet()
    
    def _initialize_sheet(self):
        """Initialize connection to Google Sheets"""
        try:
            # Define the scope
            scope = ['https://spreadsheets.google.com/feeds',
                     'https://www.googleapis.com/auth/drive']
            
            # Add credentials
            creds = ServiceAccountCredentials.from_json_keyfile_name(self.credentials_file, scope)
            
            # Authorize the clientsheet 
            client = gspread.authorize(creds)
            
            # Get the spreadsheet by ID
            spreadsheet = client.open_by_key(self.spreadsheet_id)
            
            # Get the Users_Master sheet
            self.sheet = spreadsheet.worksheet('Users_Master')
            
        except Exception as e:
            print(f"Error initializing Google Sheets connection: {e}")
            raise
    
    def _hash_password(self, password):
        """Hash password using SHA256"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def authenticate_user(self, email, password):
        """
        Authenticate user login against the existing Users_Master sheet
        
        Args:
            email (str): User email
            password (str): User password (not used since the existing system doesn't have passwords)
            
        Returns:
            dict: User data if successful, None otherwise
        """
        try:
            # Get all users from the sheet
            users = self.get_all_users()
            
            # Find user by email with Active status
            for user in users:
                if user['Email'].lower() == email.lower() and user['Access_Status'] == 'Active':
                    # Remove row info from returned data
                    user.pop('Row', None)
                    print(f"User {user['FullName']} authenticated successfully!")
                    return user
            
            print("User not found or not active!")
            return None
            
        except Exception as e:
            print(f"Error during authentication: {e}")
            return None
    
    def get_all_users(self):
        """Get all users from the Users_Master sheet"""
        try:
            # Get all values
            records = self.sheet.get_all_records()
            
            # Add row numbers to each record
            users = []
            for i, record in enumerate(records):
                record['Row'] = i + 2  # +2 because of header row
                users.append(record)
            
            return users
        except Exception as e:
            print(f"Error getting users: {e}")
            return []
    
    def get_user_by_email(self, email):
        """Get user by email"""
        try:
            users = self.get_all_users()
            for user in users:
                if user['Email'].lower() == email.lower():
                    user.pop('Row', None)
                    return user
            return None
        except Exception as e:
            print(f"Error getting user by email: {e}")
            return None

def main():
    """Main function to demonstrate the login system"""
    print("=== Python Login System with Google Sheets (TeamSync Integration) ===")
    
    # Check if credentials file exists
    if not os.path.exists('credentials.json'):
        print("Credentials file not found!")
        print("Please ensure the credentials.json file is in the same directory.")
        return
    
    try:
        # Initialize login system
        login_system = LoginSystem()
        
        print(f"Connected to spreadsheet: {login_system.spreadsheet_id}")
        print("Using Users_Master sheet for authentication")
        
        while True:
            print("\n1. Authenticate User")
            print("2. List All Users")
            print("3. Exit")
            
            choice = input("Enter your choice: ")
            
            if choice == '1':
                email = input("Enter email: ")
                
                user = login_system.authenticate_user(email, "")
                if user:
                    print(f"\nAuthentication successful!")
                    print(f"Name: {user['FullName']}")
                    print(f"Role: {user['Role']}")
                    print(f"Status: {user['Access_Status']}")
                    print(f"Join Date: {user['Join_Date']}")
                else:
                    print("Authentication failed!")
                    
            elif choice == '2':
                users = login_system.get_all_users()
                if users:
                    print("\nAll Users:")
                    print("-" * 80)
                    print(f"{'Name':<20} {'Email':<30} {'Role':<20} {'Status':<10}")
                    print("-" * 80)
                    for user in users:
                        print(f"{user['FullName']:<20} {user['Email']:<30} {user['Role']:<20} {user['Access_Status']:<10}")
                else:
                    print("No users found!")
                    
            elif choice == '3':
                print("Goodbye!")
                break
                
            else:
                print("Invalid choice!")
                
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()