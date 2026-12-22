#!/usr/bin/env python
# modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp)
"""
Kengo NAKADA
kengo.nakada@mat.shimane-u.ac.jp
kengo.nakada@gmail.com
"""


from pathlib import Path

from aandd_reader import Config
from aandd_reader.server_grpc import aandd_reader_server

from x_logger.x_logger import XLogger


# ------------------------------------------------------------
# main
# ------------------------------------------------------------
if __name__ == "__main__":
    config = Config(Path(__file__).resolve().with_name("config_aandd1_server1.yaml"))

    # DEVICE_PORT = config.DEVICE_PORT
    GRPC_HOST = config.SERVER_IP
    GRPC_PORT = config.GRPC_PORT
    DEVICE_PORT = "COM4"
    # GRPC_HOST = "10.170.10.38"
    # GRPC_PORT = 50051
    LOG_LEVEL = "INFO"

    LOGGER = XLogger(
        log_level=LOG_LEVEL,
        logger_name="JoypadServer",
    )

    aandd_reader_server(
        device_port=DEVICE_PORT,
        grpc_host=GRPC_HOST,
        grpc_port=GRPC_PORT,
        logger=LOGGER,
        log_level=LOG_LEVEL,
    )
