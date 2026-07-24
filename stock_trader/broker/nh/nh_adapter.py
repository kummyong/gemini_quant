# nh_adapter.py
"""NH투자증권 BrokerInterface 어댑터 구현체
NhApiCore를 거쳐 실계좌 REST API와 통신하며, 시스템 공통 계좌 응답 규격으로 변환합니다.
"""

import logging
from typing import Dict
from stock_trader.broker.broker_interface import BrokerInterface
from stock_trader.broker.nh.nh_api_core import NhApiCore

class NhAdapter(BrokerInterface):
    """NH투자증권 어댑터 클래스입니다.
    인증정보가 없을 경우 조용히 인메모리 Mock으로 폴백하지 않고 RuntimeError를 발생시킵니다.
    """

    def __init__(self, is_simulation: bool = False):
        self.logger = logging.getLogger(__name__)
        self.is_simulation = is_simulation
        # 인증정보가 유효하지 않으면 RuntimeError 전파됨
        self.api = NhApiCore(is_simulation=self.is_simulation)

    def get_account_summary(self) -> Dict:
        """계좌 잔고 및 보유종목을 조회하고 공통 응답 규격으로 정규화합니다."""
        return self.api.get_account_summary()

    def place_order(self, stock_code: str, quantity: int, price: float, side: str) -> Dict:
        """지정가 현금 매수/매도 주문을 집행합니다."""
        return self.api.place_order(stock_code, quantity, price, side)

    def cancel_order(self, order_no: str) -> bool:
        """미체결 주문을 취소합니다."""
        return self.api.cancel_order(order_no)

    def get_current_price(self, stock_code: str) -> float:
        """주식의 현재가를 조회합니다."""
        return self.api.get_current_price(stock_code)
