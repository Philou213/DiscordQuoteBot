from __future__ import print_function
import os.path
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
import base64
from bs4 import BeautifulSoup

# If modifying these SCOPES, delete the token.json file
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']
QUOTE_IMAGE_REFERENCE = {'sib_img_id': '1'}
QUOTE_SENDER = "contact@abc-citations.com"


def main():
    """Shows basic usage of the Gmail API.
    Lists the user's Gmail labels.
    """
    creds = None
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first time
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    # If there are no (valid) credentials available, let the user log in
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'keys/Credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    # Connect to the Gmail API
    service = build('gmail', 'v1', credentials=creds)

    # Get the list of emails
    results = service.users().messages().list(userId='me',q=f"from:{QUOTE_SENDER}").execute()
    messages = results.get('messages', [])

    if not messages:
        print('No emails.')
    else:
        recent_msg = messages[0]
        # Get the email details
        msg_data = service.users().messages().get(userId='me', id=recent_msg['id']).execute()

        # Decode the email content
        html_content = get_html_content(msg_data['payload'])
        if html_content:
            alt_description = get_image_alt_description(html_content)
            print("Image alt description:", alt_description)
        else:
            print("No HTML content found.")

        for i in range(1, len(messages)):
            #TODO: DELETE ALL EMAILS
            msg = messages[i]
            msg_data = service.users().messages().get(userId='me', id=msg['id']).execute()
            email_data = msg_data['payload']['headers']
            for values in email_data:
                name = values['name']
                if name == 'Subject':
                    print("Subject: ", values['value'])
                if name == 'From':
                    print("From: ", values['value'])


def get_html_content(payload):
    """Extract the HTML content from the email payload."""
    if 'parts' in payload:
        # Multi-part message
        for part in payload['parts']:
            if part['mimeType'] == 'text/html':
                # Get the content of the HTML part
                data = part['body'].get('data')
                if data:
                    html_content = base64.urlsafe_b64decode(data).decode('utf-8')
                    return html_content
    elif payload['mimeType'] == 'text/html':
        # Single-part message with HTML content
        data = payload['body'].get('data')
        if data:
            html_content = base64.urlsafe_b64decode(data).decode('utf-8')
            return html_content
    # If no HTML content found
    return "No HTML content found."

def get_image_alt_description(html_content):
    """Extract the alt attribute from an image tag in the HTML content."""
    soup = BeautifulSoup(html_content, 'html.parser')
    img_tag = soup.find('img', QUOTE_IMAGE_REFERENCE)
    if img_tag and 'alt' in img_tag.attrs:
        return img_tag['alt']
    return "No alt description found."