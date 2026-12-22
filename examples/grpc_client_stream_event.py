#!/usr/bin/env python
# -*- coding: utf-8 -*-
# modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp)


import time
from pathlib import Path
from typing import Any

from aandd_reader import Config
# from aandd_reader.server_grpc import AanddReaderGrpcClient
import aandd_reader.server_grpc
from device_proxy_factory import DeviceProxy
from x_logger import XLogger


def on_weight_event(payload: Any) -> None:
    print("=== EVENT RECEIVED ===")
    print(payload)
    print("=======================")


def main() -> None:
    """グラム単位のしきい値で重量イベントを一件受信し、測定を停止する。"""
    config = Config(Path(__file__).resolve().with_name("config_aandd1_server1.yaml"))

    log_level = "info"

    logger = XLogger(
        log_level=log_level,
        logger_name="aandd_reader",
    )

    # client = AanddReaderGrpcClient(
    #     config=Config,
    #     logger=logger,
    #     log_level=log_level,
    # )
    client = DeviceProxy(
        "AanddReaderGrpc",
        config=config,
        logger=logger,
        log_level=log_level,
    )

    # --- Event 測定の準備（順番はクライアント内部に閉じ込める） ---
    client.prepare_event_measurement(
        topic="weight_threshold",
        threshold_g=10.0,  # 閾値g
        above=True,
        once=True,
        # trigger_mode="mean",
        trigger_mode="raw",
        # trigger_window=3,
        # trigger_min_samples=3,
    )

    # --- 1イベント待つ ---
    event = client.wait_event()
    on_weight_event(event)

    # --- 後始末 ---
    client.stream_stop()
    time.sleep(0.1)


if __name__ == "__main__":
    main()
