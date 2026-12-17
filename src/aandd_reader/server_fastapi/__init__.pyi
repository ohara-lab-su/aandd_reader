from typing import Any, List

from ese774_frame import DeviceProxy as DeviceProxy

from aandd_reader.server_fastapi.clients.async_client import (
    AsyncAanddReaderClient,
)
from aandd_reader.server_fastapi.clients.sync_client import (
    SyncAanddReaderClient,
)
from aandd_reader.server_fastapi.routers.router import AanddReaderRouter

DEVICE_PROXY_NAME: str
DEVICE_PROXY_ALIASES: List[str]
aandd_reader_api_spec: Any

__all__: List[str]
