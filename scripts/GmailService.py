import os.path
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
import base64
from bs4 import BeautifulSoup

# If modifying these SCOPES, delete the token.json file
SCOPES = ['https://www.googleapis.com/auth/gmail.modify']
QUOTE_IMAGE_REFERENCE = {'sib_img_id': '1'}
QUOTE_SENDER = "contact@abc-citations.com"


def get_quote():
    """Get the quote of the most recent email and delete all others
    """
    service = authentication()

    # Get the list of emails
    results = service.users().messages().list(userId='me',q=f"from:{QUOTE_SENDER}").execute()
    messages = results.get('messages', [])

    if not messages:
        print('No emails.')
    else:
        recent_msg = messages[0]
        quote = get_quote_from_email(service, recent_msg)

        #Delete other emails
        for i in range(1, len(messages)):
            msg = messages[i]
            delete_email(service,msg['id'])

        if quote:
            return quote
        else:
            return None




#Authenticate to the Gmail account
def authentication():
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
    return service

#Get the html content of an email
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

#Get the image description (the quote)
def get_image_alt_description(html_content):
    """Extract the alt attribute from an image tag in the HTML content."""
    soup = BeautifulSoup(html_content, 'html.parser')
    img_tag = soup.find('img', QUOTE_IMAGE_REFERENCE)
    if img_tag and 'alt' in img_tag.attrs:
        return img_tag['alt']
    return "No alt description found."

#Get the quote from an email
def get_quote_from_email(service,email):
    msg_data = service.users().messages().get(userId='me', id=email['id']).execute()

    # Decode the email content
    html_content = get_html_content(msg_data['payload'])
    if html_content:
        alt_description = get_image_alt_description(html_content)
        return alt_description
    else:
        print("No HTML content found.")

#Put email to trash
def delete_email(service, email_id):
    service.users().messages().trash(userId='me', id=email_id).execute()
    print(f"Deleted email with ID: {email_id}")