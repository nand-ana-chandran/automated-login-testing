import openpyxl
from openpyxl import Workbook
import os
from datetime import datetime

class ExcelReporter:
    def __init__(self, file_path):
        self.file_path = file_path
        self._initialize_report()
        
    def _initialize_report(self):
        """Creates the Excel file with headers if it doesn't exist."""
        os.makedirs(os.path.dirname(self.file_path), exist_ok=True)
        if not os.path.exists(self.file_path):
            wb = Workbook()
            ws = wb.active
            ws.title = "Test Results"
            # Define columns as per requirements
            headers = ["Test Case ID", "Test Description", "Expected Result", "Actual Result", "Status", "Timestamp"]
            ws.append(headers)
            wb.save(self.file_path)
            
    def add_result(self, tc_id, desc, expected, actual, status):
        """Appends a new test result row to the Excel report."""
        wb = openpyxl.load_workbook(self.file_path)
        ws = wb.active
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ws.append([tc_id, desc, expected, actual, status, timestamp])
        wb.save(self.file_path)
