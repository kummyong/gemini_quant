import os
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = [
    'https://www.googleapis.com/auth/calendar',
    'https://www.googleapis.com/auth/tasks'
]

def finalize_auth(code):
    secretary_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    credentials_path = os.path.join(secretary_dir, 'credentials.json')
    token_path = os.path.join(secretary_dir, 'token.json')
    
    # 1단계에서 생성된 URL의 설정과 동일하게 맞춤
    flow = InstalledAppFlow.from_client_secrets_file(
        credentials_path, 
        SCOPES,
        redirect_uri='http://localhost'
    )
    
    # 이 부분에서 verifier 없이 code만으로 토큰을 가져오려면 
    # 기존 flow의 authorization_url 호출 단계가 생략되어야 하므로
    # 직접 credentials를 획득하는 방식을 시도합니다.
    try:
        flow.fetch_token(code=code)
        creds = flow.credentials
        
        with open(token_path, 'w') as token:
            token.write(creds.to_json())
        print(f"SUCCESS: {token_path} updated.")
    except Exception as e:
        print(f"FAILED: {e}")

if __name__ == "__main__":
    code = os.environ.get("GOOGLE_AUTH_CODE", "")
    if not code:
        code = input("인증 코드 입력: ").strip()
    finalize_auth(code)
