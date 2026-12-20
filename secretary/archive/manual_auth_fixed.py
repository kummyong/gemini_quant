import os
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = [
    'https://www.googleapis.com/auth/calendar',
    'https://www.googleapis.com/auth/tasks'
]

def main():
    secretary_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    credentials_path = os.path.join(secretary_dir, 'credentials.json')
    token_path = os.path.join(secretary_dir, 'token.json')
    
    flow = InstalledAppFlow.from_client_secrets_file(
        credentials_path, 
        SCOPES,
        redirect_uri='http://localhost'
    )
    
    auth_url, _ = flow.authorization_url(prompt='consent', access_type='offline')
    
    print("\n" + "="*60)
    print("1. 아래 URL을 복사하여 브라우저에서 승인해 주세요:")
    print(f"\n{auth_url}\n")
    print("2. 승인 후 리다이렉트된 URL(localhost...)을 전체 복사하여 입력해 주세요.")
    print("="*60 + "\n")
    
    try:
        response_url = input("리다이렉트된 URL 입력: ").strip()
        if not response_url:
            return

        flow.fetch_token(authorization_response=response_url)
        creds = flow.credentials
        with open(token_path, 'w') as token:
            token.write(creds.to_json())
        print("\n[Success] token.json이 성공적으로 갱신되었습니다!")
    except Exception as e:
        print(f"\n[Error] 인증 실패: {e}")

if __name__ == "__main__":
    main()
