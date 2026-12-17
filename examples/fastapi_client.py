#!/usr/bin/env python
"""
Kengo NAKADA:
https://github.com/shimane-dev, https://github.com/kengo-nakada
kengo.nakada@mat.shimane-u.ac.jp, kengo.nakada@gmail.com
"""

# import pytest
import asyncio

import logging
from pathlib import Path

from aandd_reader import Config
# from aandd_reader import AsyncAanddReaderClient
# from aandd_reader.server_fastapi.clients import AsyncAanddReaderClient
import aandd_reader.server_fastapi
from device_proxy_factory import DeviceProxy
from x_logger import XLogger

# httpx のログを WARNING レベル以上にする（INFO を抑制）
logging.getLogger("httpx").setLevel(logging.WARNING)


# @pytest.mark.asyncio
# async def test_fastapi_async_meas():
async def main() -> None:
    """ese774 サーバーから現在の計量値を非同期で取得する。"""
    # HERE = Path(__file__).parent
    # Config.load_yaml(HERE / "config_aandd1_server1.yaml")

    # Config.load_yaml("config_aandd1_server1.yaml")
    config = Config(Path(__file__).resolve().with_name("config_aandd2_server4.yaml"))

    log_level = "info"

    logger = XLogger(
        log_level="info",
        logger_name=config.CLIENT_LOGGER_NAME,
    )
    # client = AsyncAanddReaderClient(
    #     config=Config,
    #     logger=logger,
    #     log_level=log_level,
    # )
    client = DeviceProxy(
        "AanddReader",
        config=config,
        logger=logger,
        log_level=log_level,
    )

    ret = await client.meas()
    print(ret)
    # assert "result" == "result"
    # send_command("unknown")  # これはエラーになる


if __name__ == "__main__":
    asyncio.run(main())
