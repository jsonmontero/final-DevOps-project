import sys
import requests
from PySide6.QtWidgets import QApplication, QDialog, QMessageBox, QTableWidgetItem, QPushButton
from PySide6.QtCore import Qt
from user_crud_ui import Ui_Dialog

class UserCRUDApp(QDialog):
    def __init__(self):
        super().__init__()
        
        # Initialize UI from Qt Designer
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)
        
        # API configuration
        self.api_url = "http://127.0.0.1:8000/api/users/"
        
        # Connect buttons to functions
        self.ui.add_button.clicked.connect(self.add_user)
        self.ui.refresh_button.clicked.connect(self.load_users)
        self.ui.delete_button.clicked.connect(self.delete_user)
        self.ui.update_button.clicked.connect(self.update_user)
        
        # Add Exit button if it doesn't exist in your design
        if not hasattr(self.ui, 'exit_button'):
            self.ui.exit_button = QPushButton("Exit")
            # Add the button to your layout - adjust based on your actual layout
            if hasattr(self.ui, 'verticalLayout'):
                self.ui.verticalLayout.addWidget(self.ui.exit_button)
            self.ui.exit_button.clicked.connect(self.close_application)
        
        # Remove or handle the default buttonBox if it exists
        if hasattr(self.ui, 'buttonBox'):
            self.ui.buttonBox.accepted.connect(self.add_user)
            self.ui.buttonBox.rejected.connect(self.close_application)  # Connect Cancel to exit
        
        # Setup table columns if using QTableWidget
        if hasattr(self.ui, 'users_list') and hasattr(self.ui.users_list, 'setColumnCount'):
            self.ui.users_list.setColumnCount(2)
            self.ui.users_list.setHorizontalHeaderLabels(["Code", "Name"])
        
        # Load users when app starts
        self.load_users()
        
        # Set window title
        self.setWindowTitle("User CRUD - Django API Client")
    
    def load_users(self):
        """Load all users from Django API"""
        try:
            response = requests.get(self.api_url)
            if response.status_code == 200:
                users = response.json()
                
                # Clear the table
                if hasattr(self.ui.users_list, 'setRowCount'):
                    self.ui.users_list.setRowCount(0)
                    
                    for row, user in enumerate(users):
                        self.ui.users_list.insertRow(row)
                        self.ui.users_list.setItem(row, 0, QTableWidgetItem(str(user['code'])))
                        self.ui.users_list.setItem(row, 1, QTableWidgetItem(user['name']))
                else:
                    # Fallback for QListWidget
                    self.ui.users_list.clear()
                    for user in users:
                        item_text = f"{user['code']} - {user['name']}"
                        self.ui.users_list.addItem(item_text)
                    
            else:
                self.show_error("Error loading users from API")
                
        except Exception as e:
            self.show_error(f"Connection error: {str(e)}")
    
    def add_user(self):
        """Add a new user via API"""
        code = self.ui.code_input.text().strip()
        name = self.ui.name_input.text().strip()
        
        if not code or not name:
            self.show_error("Please enter both code and name")
            return
        
        try:
            user_data = {
                "code": int(code),
                "name": name
            }
            
            response = requests.post(self.api_url, json=user_data)
            
            if response.status_code == 201:
                self.show_success("User added successfully!")
                self.clear_inputs()
                self.load_users()
            else:
                self.show_error(f"Error adding user: {response.text}")
                
        except ValueError:
            self.show_error("Code must be a number")
        except Exception as e:
            self.show_error(f"Error: {str(e)}")
    
    def delete_user(self):
        """Delete selected user"""
        try:
            if hasattr(self.ui.users_list, 'currentRow') and self.ui.users_list.currentRow() >= 0:
                # For QTableWidget
                row = self.ui.users_list.currentRow()
                code_item = self.ui.users_list.item(row, 0)
                if code_item:
                    user_code = int(code_item.text())
            else:
                # For QListWidget
                selected_item = self.ui.users_list.currentItem()
                if not selected_item:
                    self.show_error("Please select a user to delete")
                    return
                user_code = int(selected_item.text().split(" - ")[0])
            
            response = requests.delete(f"{self.api_url}{user_code}/")
            
            if response.status_code == 204:
                self.show_success("User deleted successfully!")
                self.load_users()
            else:
                self.show_error("Error deleting user")
                
        except Exception as e:
            self.show_error(f"Error: {str(e)}")
    
    def update_user(self):
        """Update selected user"""
        try:
            if hasattr(self.ui.users_list, 'currentRow') and self.ui.users_list.currentRow() >= 0:
                # For QTableWidget
                row = self.ui.users_list.currentRow()
                code_item = self.ui.users_list.item(row, 0)
                if code_item:
                    old_code = int(code_item.text())
            else:
                # For QListWidget
                selected_item = self.ui.users_list.currentItem()
                if not selected_item:
                    self.show_error("Please select a user to update")
                    return
                old_code = int(selected_item.text().split(" - ")[0])
            
            code = self.ui.code_input.text().strip()
            name = self.ui.name_input.text().strip()
            
            if not code or not name:
                self.show_error("Enter new code and name")
                return
            
            user_data = {
                "code": int(code),
                "name": name
            }
            
            response = requests.put(f"{self.api_url}{old_code}/", json=user_data)
            
            if response.status_code == 200:
                self.show_success("User updated successfully!")
                self.clear_inputs()
                self.load_users()
            else:
                self.show_error("Error updating user")
                
        except Exception as e:
            self.show_error(f"Error: {str(e)}")
    
    def close_application(self):
        """Close the application and exit completely"""
        sys.exit(0)
    
    def clear_inputs(self):
        """Clear input fields"""
        self.ui.code_input.clear()
        self.ui.name_input.clear()
    
    def show_error(self, message):
        """Show error message dialog"""
        QMessageBox.critical(self, "Error", message)
    
    def show_success(self, message):
        """Show success message dialog"""
        QMessageBox.information(self, "Success", message)

def main():
    app = QApplication(sys.argv)
    
    window = UserCRUDApp()
    window.exec()

if __name__ == "__main__":
    main()
