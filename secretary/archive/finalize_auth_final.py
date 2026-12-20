import os
import json
import requests
from google_auth_oauthlib.flow import InstalledAppFlow

# 로컬 테스트(http)를 위해 보안 체크 일시 해제
os.environ['OAUTHLIB_INSECURE_TRANSPORT'] = '1'

# 이전에 사용한 고정된 verifier
VERIFIER = "fixed_verifier_for_gemini_cli_session_20260419"

SCOPES = [
    'https://www.googleapis.com/auth/calendar',
    'https://www.googleapis.com/auth/tasks'
]

def finalize(auth_response):
    secretary_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    credentials_path = os.path.join(secretary_dir, 'credentials.json')
    token_path = os.path.join(secretary_dir, 'token.json')
    
    flow = InstalledAppFlow.from_client_secrets_file(
        credentials_path, 
        SCOPES,
        redirect_uri='http://localhost'
    )
    
    try:
        # fetch_token 시에 verifier를 명시적으로 전달
        flow.fetch_token(authorization_response=auth_response, code_verifier=VERIFIER)
        creds = flow.credentials
        
        with open(token_path, 'w') as token:
            token.write(creds.to_json())
        print("SUCCESS")
    except Exception as e:
        print(f"FAILED: {e}")

if __name__ == "__main__":
    url = os.environ.get("GOOGLE_AUTH_REDIRECT_URL", "")
    if not url:
        url = input("리다이렉트된 URL 입력: ").strip()
    finalize(url)
