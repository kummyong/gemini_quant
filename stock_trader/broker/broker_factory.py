import os
import configparser
from typing import Dict, List
from stock_trader import config
from stock_trader.broker.broker_interface import BrokerInterface
from stock_trader.broker.kiwoom.kiwoom_adapter import KiwoomAdapter
from stock_trader.broker.adapters.mock_adapters import KoreaInvestmentAdapter, NhInvestmentAdapter

class BrokerFactory:
    """
    다중 증권사 어댑터를 설정 로드 후 생성 및 관리하는 싱글톤 팩토리입니다.
    """
    _instance = None
    _brokers: Dict[str, BrokerInterface] = {}
    SUPPORTED_BROKERS = {"KIWOOM", "KOREA_INVEST", "NH_INVEST"}

    def __new__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super(BrokerFactory, cls).__new__(cls, *args, **kwargs)
        return cls._instance

    @classmethod
    def get_broker(cls, name: str) -> BrokerInterface:
        name_upper = name.strip().upper()
        if name_upper not in cls.SUPPORTED_BROKERS:
            raise ValueError(f"지원하지 않는 증권사입니다: {name}")

        if name_upper not in cls._brokers:
            if name_upper == "KIWOOM":
                cls._brokers[name_upper] = KiwoomAdapter()
            elif name_upper == "KOREA_INVEST":
                cls._brokers[name_upper] = KoreaInvestmentAdapter()
            elif name_upper == "NH_INVEST":
                try:
                    from stock_trader.broker.nh.nh_adapter import NhAdapter
                    cls._brokers[name_upper] = NhAdapter()
                except Exception:
                    cls._brokers[name_upper] = NhInvestmentAdapter()
        return cls._brokers[name_upper]

    @classmethod
    def get_active_brokers(cls) -> List[str]:
        raw_brokers = getattr(config, "ACTIVE_BROKERS", os.environ.get("ACTIVE_BROKERS", "KIWOOM"))
        if isinstance(raw_brokers, str):
            brokers = [b.strip().upper() for b in raw_brokers.split(",") if b.strip()]
        elif isinstance(raw_brokers, (list, tuple)):
            brokers = [str(b).strip().upper() for b in raw_brokers if str(b).strip()]
        else:
            brokers = ["KIWOOM"]

        if not brokers:
            brokers = ["KIWOOM"]

        for b in brokers:
            if b not in cls.SUPPORTED_BROKERS:
                raise ValueError(f"지원하지 않는 증권사입니다: {b}")

        return brokers

