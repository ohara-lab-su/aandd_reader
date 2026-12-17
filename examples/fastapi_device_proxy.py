#!/usr/bin/env python
"""
Kengo NAKADA:
https://github.com/shimane-dev, https://github.com/kengo-nakada
kengo.nakada@mat.shimane-u.ac.jp, kengo.nakada@gmail.com
"""

import asyncio
import logging
from pathlib import Path

# from ese774_frame import DeviceProxy
from aandd_reader import Config
# from aandd_reader.server_fastapi import DeviceProxy
from device_proxy_factory import DeviceProxy

# from aandd_reader import AsyncAanddReaderClient
from x_logger import XLogger

# 接続先で起動しているサーバーに合わせて "ese774" または "grpc" を選ぶ。
TRANSPORT = "ese774"


async def main() -> None:
    """選んだ方式で現在の計量値を非同期で取得する。"""
    if TRANSPORT == "ese774":
        import aandd_reader.server_fastapi

        logging.getLogger("httpx").setLevel(logging.WARNING)
        device_name = "AanddReader"
    elif TRANSPORT == "grpc":
        import aandd_reader.server_grpc

        device_name = "AanddReaderGrpc"
    else:
        raise ValueError(f"Unknown transport: {TRANSPORT}")

    # HERE = Path(__file__).parent
    # Config.load_yaml(HERE / "config_aandd1_server1.yaml")

    # Config.load_yaml("config_aandd1_server1.yaml")
    config = Config(Path(__file__).resolve().with_name("config_aandd2_server4.yaml"))

    log_level = "info"
    logger = XLogger(
        log_level=log_level,
        logger_name=config.CLIENT_LOGGER_NAME,
    )

    # client = AsyncAanddReaderClient(
    #     config=Config,
    #     logger=logger,
    #     log_level=log_level,
    # )
    client = DeviceProxy(
        device_name,
        config=config,
        logger=logger,
        log_level=log_level,
        async_mode=True,
    )
    ret = await client.meas()
    print(ret)


if __name__ == "__main__":
    asyncio.run(main())
