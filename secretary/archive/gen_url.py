import hashlib
import base64
import os
from google_auth_oauthlib.flow import InstalledAppFlow

# 고정된 verifier (인증 세션 유지를 위함)
VERIFIER = "fixed_verifier_for_gemini_cli_session_20260419"
challenge = base64.urlsafe_b64encode(hashlib.sha256(VERIFIER.encode()).digest()).decode().split('=')[0]

SCOPES = [
    'https://www.googleapis.com/auth/calendar',
    'https://www.googleapis.com/auth/tasks'
]

def generate():
    secretary_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    credentials_path = os.path.join(secretary_dir, 'credentials.json')
    flow = InstalledAppFlow.from_client_secrets_file(
        credentials_path, 
        SCOPES,
        redirect_uri='http://localhost'
    )
    
    auth_url, _ = flow.authorization_url(
        prompt='consent', 
        access_type='offline',
        code_challenge=challenge,
        code_challenge_method='S256'
    )
    print(auth_url)

if __name__ == "__main__":
    generate()
