# test_nh_adapter.py
"""Tests for NH Investment adapter (Phase 0 & Phase 1).
Ensures that:
- ACTIVE_BROKERS parsing works dynamically with environment variables and defaults to KIWOOM.
- Unsupported broker in ACTIVE_BROKERS raises ValueError immediately.
- Missing NH credentials raise RuntimeError instead of silently falling back to mock mode.
"""

import os
import unittest
from unittest.mock import patch
from stock_trader import config
from stock_trader.broker.broker_factory import BrokerFactory
from stock_trader.broker.nh.nh_api_core import NhApiCore
from stock_trader.broker.nh.nh_adapter import NhAdapter

class NhAdapterPhase01Tests(unittest.TestCase):
    def setUp(self):
        self.original_active_brokers = getattr(config, "ACTIVE_BROKERS", "KIWOOM")

    def tearDown(self):
        config.ACTIVE_BROKERS = self.original_active_brokers

    def test_default_active_brokers(self):
        """기본 설정 상태에서는 활성 브로커가 KIWOOM으로 유지되어야 함"""
        config.ACTIVE_BROKERS = "KIWOOM"
        active = BrokerFactory.get_active_brokers()
        self.assertEqual(active, ["KIWOOM"])

    def test_multi_active_brokers_parsing(self):
        """콤마 구분 및 공백/소문자 처리 포함 멀티 브로커 동적 파싱 검증"""
        config.ACTIVE_BROKERS = " kiwoom , nh_invest "
        active = BrokerFactory.get_active_brokers()
        self.assertEqual(active, ["KIWOOM", "NH_INVEST"])

    def test_unsupported_active_broker_raises_value_error(self):
        """미지원 증권사가 포함되면 ValueError가 발생해야 함"""
        config.ACTIVE_BROKERS = "KIWOOM, UNKNOWN_BROKER"
        with self.assertRaises(ValueError):
            BrokerFactory.get_active_brokers()

    @patch.dict(os.environ, {}, clear=True)
    def test_missing_credentials_raises_runtime_error(self):
        """인증 정보(App Key 등)가 없을 때 조용히 Mock으로 폴백하지 않고 RuntimeError 발생 검증"""
        with self.assertRaises(RuntimeError) as ctx:
            NhApiCore(is_simulation=False)
        self.assertIn("인증정보가 부족합니다", str(ctx.exception))

        with self.assertRaises(RuntimeError):
            NhAdapter(is_simulation=False)

    @patch.dict(os.environ, {
        "NH_APP_KEY": "test_app_key",
        "NH_APP_SECRET": "test_app_secret",
        "NH_ACCOUNT_NO": "1234567890"
    })
    def test_valid_credentials_initialization(self):
        """인증 정보 제공 시 정상 인스턴스화 검증"""
        core = NhApiCore(is_simulation=False)
        self.assertEqual(core.config["app_key"], "test_app_key")
        adapter = NhAdapter(is_simulation=False)
        self.assertIsNotNone(adapter.api)

if __name__ == "__main__":
    unittest.main()
