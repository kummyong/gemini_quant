# nh_api_core.py
"""NH투자증권 REST API 연동 핵심 통신 모듈 (Skeleton & Credentials Validator)
공식 REST API 명세서가 전달된 후 엔드포인트 및 요청/응답 변환을 확장 구현합니다.
"""

import os
import configparser
import logging
from typing import Dict, Optional

class NhApiCore:
    def __init__(self, is_simulation: bool = False):
        self.logger = logging.getLogger(__name__)
        self.is_simulation = is_simulation
        self.config = self._load_config()
        self._validate_config()

    def _load_config(self) -> Dict[str, str]:
        """환경변수 및 config.ini 파일에서 NH투자증권 인증 정보를 로드합니다."""
        config_data = {
            "base_url": os.environ.get("NH_BASE_URL", ""),
            "app_key": os.environ.get("NH_APP_KEY", ""),
            "app_secret": os.environ.get("NH_APP_SECRET", ""),
            "account_no": os.environ.get("NH_ACCOUNT_NO", ""),
        }

        # 환경 변수에 정보가 없는 경우 config.ini 파일 탐색
        if not (config_data["app_key"] and config_data["app_secret"] and config_data["account_no"]):
            ini_path = os.path.join(os.path.dirname(__file__), "config.ini")
            if os.path.exists(ini_path):
                cp = configparser.ConfigParser()
                cp.read(ini_path, encoding="utf-8")
                section = "NH_MOCK" if self.is_simulation else "NH_REAL"
                if section in cp:
                    sec = cp[section]
                    config_data["base_url"] = config_data["base_url"] or sec.get("base_url", "")
                    config_data["app_key"] = config_data["app_key"] or sec.get("app_key", "")
                    config_data["app_secret"] = config_data["app_secret"] or sec.get("app_secret", "")
                    config_data["account_no"] = config_data["account_no"] or sec.get("account_no", "")

        return config_data

    def _validate_config(self):
        """인증 필수 키 검증 - 부족 시 절대 Mock으로 조용히 폴백하지 않고 RuntimeError를 발생시킵니다."""
        missing = []
        if not self.config.get("app_key"):
            missing.append("app_key")
        if not self.config.get("app_secret"):
            missing.append("app_secret")
        if not self.config.get("account_no"):
            missing.append("account_no")

        if missing:
            err_msg = (
                f"NH투자증권({ 'MOCK' if self.is_simulation else 'REAL' }) 인증정보가 부족합니다: "
                f"{', '.join(missing)}. stock_trader/broker/nh/config.ini 파일이나 환경변수(NH_APP_KEY 등)를 설정하십시오."
            )
            self.logger.error(err_msg)
            raise RuntimeError(err_msg)

    def get_account_summary(self) -> Dict:
        """[Phase 2 구현 예정] 잔고 및 예수금 조회"""
        raise NotImplementedError("공식 NH REST API 명세서 수령 후 구현 예정입니다.")

    def place_order(self, stock_code: str, quantity: int, price: float, side: str) -> Dict:
        """[Phase 2 구현 예정] 주식 매수/매도 주문"""
        raise NotImplementedError("공식 NH REST API 명세서 수령 후 구현 예정입니다.")

    def cancel_order(self, order_no: str) -> bool:
        """[Phase 2 구현 예정] 미체결 주문 취소"""
        raise NotImplementedError("공식 NH REST API 명세서 수령 후 구현 예정입니다.")

    def get_current_price(self, stock_code: str) -> float:
        """[Phase 2 구현 예정] 현재가 조회"""
        raise NotImplementedError("공식 NH REST API 명세서 수령 후 구현 예정입니다.")
