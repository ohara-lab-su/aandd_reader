"""A&D 電子天秤の gRPC サーバーとクライアントの公開入口。"""

from grpc_frame import DeviceProxy, register_device_proxy

from aandd_reader.server_grpc.async_client import AsyncAanddReaderGrpcClient
from aandd_reader.server_grpc.server import aandd_reader_server
from aandd_reader.server_grpc.sync_client import AanddReaderGrpcClient

DEVICE_PROXY_NAME = "AanddReaderGrpc"

register_device_proxy(
    DEVICE_PROXY_NAME,
    async_client_cls=AsyncAanddReaderGrpcClient,
    sync_client_cls=AanddReaderGrpcClient,
    default_async_mode=False,
)

__all__ = [
    "AanddReaderGrpcClient",
    "AsyncAanddReaderGrpcClient",
    "DEVICE_PROXY_NAME",
    "DeviceProxy",
    "aandd_reader_server",
]
