import sys
import os

# 경로 설정
BASE_DIR = "/root/workspace/gemini-quant"
sys.path.append(BASE_DIR)
sys.path.append(os.path.join(BASE_DIR, "stock_trader/ai"))
sys.path.append(os.path.join(BASE_DIR, "stock_trader/broker/kiwoom/Kiwoom_MCP_Server"))

from stock_trader.ai.agent_skills import get_account_summary, get_balance

def main():
    print("=== [계좌 요약 정보] ===")
    summary = get_account_summary()
    print(summary)
    
    print("\n=== [보유 종목 현황] ===")
    balance = get_balance(is_detailed=True)
    print(balance)

if __name__ == "__main__":
    main()
