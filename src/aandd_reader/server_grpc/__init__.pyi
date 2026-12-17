from typing import Any, Literal, Optional, overload

from .async_client import AsyncAanddReaderGrpcClient as AsyncAanddReaderGrpcClient
from .sync_client import AanddReaderGrpcClient as AanddReaderGrpcClient
from .server import aandd_reader_server as aandd_reader_server
DEVICE_PROXY_NAME: Literal["AanddReaderGrpc"]

@overload
def DeviceProxy(
    device_class: Literal["AanddReaderGrpc"],
    *args: Any,
    async_mode: Literal[False] = False,
    forward_logs: bool = True,
    **kwargs: Any,
) -> AanddReaderGrpcClient: ...

@overload
def DeviceProxy(
    device_class: Literal["AanddReaderGrpc"],
    *args: Any,
    async_mode: Literal[True],
    forward_logs: bool = True,
    **kwargs: Any,
) -> AsyncAanddReaderGrpcClient: ...

def DeviceProxy(
    device_class: str,
    *args: Any,
    async_mode: Optional[bool] = None,
    forward_logs: bool = True,
    **kwargs: Any,
) -> Any: ...

__all__ = [
    "AanddReaderGrpcClient",
    "AsyncAanddReaderGrpcClient",
    "DEVICE_PROXY_NAME",
    "DeviceProxy",
    "aandd_reader_server",
]
