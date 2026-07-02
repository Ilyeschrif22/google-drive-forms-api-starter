from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
import json
import os

SCOPES = [
    "https://www.googleapis.com/auth/drive.readonly",
    "https://www.googleapis.com/auth/forms.body.readonly",
    "https://www.googleapis.com/auth/spreadsheets.readonly"
]

FORM_MIME = "application/vnd.google-apps.form"
TOKEN_PATH = "token.json"
CREDENTIALS_PATH = "credentials.json"


def get_google_credentials():
    if os.path.exists(TOKEN_PATH):
        creds = Credentials.from_authorized_user_file(TOKEN_PATH, SCOPES)
        if creds and creds.valid:
            return creds

    flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_PATH, SCOPES)
    creds = flow.run_local_server(port=0)

    with open(TOKEN_PATH, "w", encoding="utf-8") as token:
        token.write(creds.to_json())

    return creds


def start_api(creds):
    forms_service = build("forms", "v1", credentials=creds)
    drive_service = build("drive", "v3", credentials=creds)
    sheets_service = build("sheets", "v4", credentials=creds)
    return forms_service, drive_service,sheets_service


def save_forms_to_json(service):
    results = service.files().list(
        q=f"mimeType='{FORM_MIME}'",
        fields="files(id, name, createdTime, modifiedTime)",
        pageSize=100,
    ).execute()

    with open("forms.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=4)

    return results

def get_forms_details(forms_service, results):
    return [
        forms_service.forms().get(formId=f["id"]).execute()
        for f in results.get("files", [])
    ]

def get_form_responses(sheets_service, sheet_ids):

    if not sheet_ids:
        return

    for i, sheet_id in enumerate(sheet_ids):

        try:
            data = sheets_service.spreadsheets().values().get(
                spreadsheetId=sheet_id,
                range="A:Z"
            ).execute()

            print(json.dumps(data, indent=4))

        except Exception as e:
            print(f"Error for sheet {sheet_id}:", e)


    
    

def main():
    creds = get_google_credentials()
    forms_service,drive_service, sheets_service = start_api(creds)
    results = save_forms_to_json(drive_service)

    form_details = get_forms_details(forms_service, results)
    print(form_details)

    
    sheet_ids = [form["linkedSheetId"] for form in form_details]

    get_form_responses(sheets_service, sheet_ids)


if __name__ == "__main__":
    main()
