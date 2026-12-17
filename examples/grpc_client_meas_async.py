#!/usr/bin/env python
"""
Kengo NAKADA:
https://github.com/shimane-dev, https://github.com/kengo-nakada
kengo.nakada@mat.shimane-u.ac.jp, kengo.nakada@gmail.com
"""
from __future__ import annotations
import asyncio
from pathlib import Path

from aandd_reader import Config

# from aandd_reader.server_grpc import AanddReaderGrpcClient
# from aandd_reader.server_grpc import AsyncAanddReaderGrpcClient
import aandd_reader.server_grpc
from device_proxy_factory import DeviceProxy
from x_logger import XLogger

# logging.basicConfig(level="INFO")
# logger = logging.getLogger("aandd_meas_grpc")


async def main() -> None:
    """gRPC サーバーから現在の計量値を非同期で取得する。"""
    config = Config(Path(__file__).resolve().with_name("config_aandd1_server1.yaml"))

    log_level = "info"

    logger = XLogger(
        log_level=log_level,
        logger_name=config.CLIENT_LOGGER_NAME,
    )

    # client = AsyncAanddReaderGrpcClient(
    #     config=Config,
    #     # server_ip="10.170.10.38",
    #     # server_port=50051,  # gRPC
    #     # timeout_sec=0.5,  # 入力しなければ、None がデフォでNonだと 0.5 になる
    #     logger=logger,
    #     log_level=log_level,
    # )
    client = DeviceProxy(
        "AanddReaderGrpc",
        config=config,
        logger=logger,
        log_level=log_level,
        async_mode=True,
    )

    # client.reset()
    # time.sleep(0.5)

    ret = await client.meas()
    print(ret)


if __name__ == "__main__":
    asyncio.run(main())
