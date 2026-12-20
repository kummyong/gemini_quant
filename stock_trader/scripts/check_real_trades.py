import sys
import os
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.append(os.path.join(BASE_DIR, "stock_trader", "broker", "kiwoom", "Kiwoom_MCP_Server"))
from kiwoom_mcp import KiwoomApiManager, KiwoomConfig

def check():
    config = KiwoomConfig(mode='MOCK')
    api = KiwoomApiManager(config)
    # ka10014: 당일 체결 내역 조회 (또는 유사한 API ID)
    # 여기서는 kt00018(계좌 잔고)을 다시 한번 정밀하게 확인
    print("--- [API 직접 조회: 현재 보유 종목 및 당일 변동] ---")
    res = api.get_account_balance(qry_tp='2')
    if res:
        # 응답 데이터 중 종목 리스트 확인
        stocks = res.get('output1', []) or res.get('stk_dt_pole_chart_qry', [])
        # 실제 응답 키 확인을 위해 전체 출력
        import json
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print("API 응답 없음")

if __name__ == "__main__":
    check()
