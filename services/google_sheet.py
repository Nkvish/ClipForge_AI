import gspread
from google.oauth2.service_account import Credentials
from pathlib import Path

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

CREDS_FILE = Path("credentials/google_service_account.json")


class GoogleSheet:

    def __init__(self):
        creds = Credentials.from_service_account_file(
            CREDS_FILE,
            scopes=SCOPES
        )

        self.client = gspread.authorize(creds)

    def worksheet(self, spreadsheet_id, sheet_name):
        return self.client.open_by_key(spreadsheet_id).worksheet(sheet_name)

    def read_all(self, spreadsheet_id, sheet_name):
        return self.worksheet(
            spreadsheet_id,
            sheet_name
        ).get_all_records()

    def update_cell(self, spreadsheet_id, sheet_name, row, column, value):
        ws = self.worksheet(
            spreadsheet_id,
            sheet_name
        )

        ws.update_cell(row, column, value)
    def update_cells(self, spreadsheet_id, sheet_name, row, values):

        ws = self.worksheet(
            spreadsheet_id,
            sheet_name
        )

        for column, value in values.items():
            ws.update_cell(row, column, value)

sheet = GoogleSheet()