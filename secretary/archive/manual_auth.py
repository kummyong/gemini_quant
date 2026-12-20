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
    
    # console 기반 인증을 유도하는 설정
    flow = InstalledAppFlow.from_client_secrets_file(
        credentials_path, 
        SCOPES
    )
    
    # 로컬 서버를 띄우지 않고 코드를 직접 입력받는 구식 방식은 최근 라이브러리에서 redirect_uri=urn:ietf:wg:oauth:2.0:oob 로 막혀있음.
    # 대신, verifier를 고정하거나 수동으로 처리하는 방법 대신 가장 확실한 방법을 안내합니다.
    
    auth_url, _ = flow.authorization_url(prompt='consent', access_type='offline')
    
    print("\n" + "="*60)
    print("새로운 인증 세션이 시작되었습니다.")
    print("아래 URL을 다시 방문하여 새로운 코드를 발급받아주세요:")
    print(f"\n{auth_url}\n")
    print("발급받은 후 리다이렉트된 URL을 여기에 입력해주세요.")
    print("="*60 + "\n")
    
    response_url = input("URL 입력: ").strip()
    
    try:
        flow.fetch_token(authorization_response=response_url)
        creds = flow.credentials
        with open(token_path, 'w') as token:
            token.write(creds.to_json())
        print("\n[Success] token.json이 갱신되었습니다!")
    except Exception as e:
        print(f"\n[Error] 실패: {e}")

if __name__ == "__main__":
    main()
