import os
import sys
import unittest
from unittest.mock import patch, MagicMock

# 경로 설정
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(BASE_DIR)

from local_intent_router import get_local_decision, get_top_n_decisions, router
from telegram_listener import get_ai_teacher_decision, execute_and_report

class TestTokenOptimization(unittest.TestCase):
    def test_rule_based_routing(self):
        """1. 룰 기반 라우팅이 정상적으로 동작하고 confidence 1.0을 반환하는지 테스트"""
        test_cases = [
            ("도움말 보여줘", "get_help", {}),
            ("help", "get_help", {}),
            ("계좌 상태 확인", "get_account_summary", {}),
            ("내 예수금 얼마 있어?", "get_account_summary", {}),
            ("잔고 확인해줘", "get_balance", {"is_detailed": False}),
            ("보유 종목 자세히 보여줘", "get_balance", {"is_detailed": True}),
            ("시스템 상태 어때?", "get_system_status", {}),
            ("cpu 온도랑 메모리 체크", "get_system_status", {}),
            ("내일 일정 알려줘", "list_google_events", {}),
            ("구글 캘린더 스케줄", "list_google_events", {}),
            ("삼성전자 주가 얼마야?", "get_stock_price", {"stock_code": "005930"}),
            ("하이닉스 현재가 조회", "get_stock_price", {"stock_code": "000660"}),
            ("카카오 차트 그려줘", "get_daily_chart", {"stock_code": "035720"}),
        ]
        
        for query, expected_intent, expected_params in test_cases:
            intent, params, conf = get_local_decision(query)
            self.assertEqual(intent, expected_intent, f"Query '{query}' expected intent '{expected_intent}' but got '{intent}'")
            self.assertEqual(params, expected_params, f"Query '{query}' expected params '{expected_params}' but got '{params}'")
            self.assertEqual(conf, 1.0, f"Query '{query}' expected confidence 1.0 but got {conf}")
            print(f"✅ PASSED Rule-based routing: '{query}' -> {intent} (conf: {conf})")

    @patch("requests.post")
    def test_dynamic_tool_filtering(self, mock_post):
        """2. AI fallback 시 SYSTEM_TOOLS가 동적으로 필터링되어 전송되는지 테스트"""
        # 임의의 API 키 설정
        os.environ["GEMINI_API_KEY"] = "fake_api_key"
        
        # mock 응답 객체 설정
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "candidates": [
                {
                    "content": {
                        "parts": [
                            {
                                "functionCall": {
                                    "name": "place_order",
                                    "args": {"stock_code": "005930", "quantity": 10, "price": 70000, "side": "BUY"}
                                }
                            }
                        ]
                    }
                }
            ]
        }
        mock_post.return_value = mock_response

        # 애매한 입력으로 AI Fallback 유도
        text_input = "삼성전자 10주 사줘"
        intent, params, conf = get_ai_teacher_decision(text_input)

        # requests.post 호출 확인
        self.assertTrue(mock_post.called)
        
        # payload 추출
        called_args, called_kwargs = mock_post.call_args
        payload = called_kwargs.get("json", {})
        
        # 도구가 동적으로 필터링되었는지 검증
        tools = payload.get("tools", [{}])[0].get("function_declarations", [])
        
        # 전체 도구(9개)가 아니라 상위 인텐트에 관련된 필터링된 도구들만 들어갔는지 확인
        self.assertLess(len(tools), 9, f"Expected filtered tools count to be less than 9 but got {len(tools)}")
        print(f"✅ PASSED Dynamic Tool Filtering: Sent {len(tools)} tools instead of 9 tools.")
        
        # place_order 도구가 포함되어 있는지 확인
        tool_names = [t["name"] for t in tools]
        self.assertIn("place_order", tool_names)

    @patch("requests.post")
    def test_chitchat_handling(self, mock_post):
        """3. 일상 대화(CHITCHAT)에 대해 텍스트 답변으로 정상 복귀 및 실행 완료되는지 테스트"""
        os.environ["GEMINI_API_KEY"] = "fake_api_key"
        
        # mock 응답 객체 설정 (이번에는 text 응답)
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = {
            "candidates": [
                {
                    "content": {
                        "parts": [
                            {
                                "text": "안녕하세요! 저는 주식 자동매매 비서입니다."
                            }
                        ]
                    }
                }
            ]
        }
        mock_post.return_value = mock_response

        intent, params, conf = get_ai_teacher_decision("안녕 반가워")
        self.assertEqual(intent, "CHITCHAT")
        self.assertEqual(params, {"reply": "안녕하세요! 저는 주식 자동매매 비서입니다."})
        print(f"✅ PASSED Chitchat handling: '안녕 반가워' -> {intent} (reply: {params['reply']})")

if __name__ == "__main__":
    unittest.main()
