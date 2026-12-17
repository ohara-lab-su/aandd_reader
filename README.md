# AAndD_Reader

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://github.com/ohara-lab-su/aandd_reader/blob/main/README.md)
[![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://github.com/ohara-lab-su/aandd_reader/blob/main/README.ja.md)

[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Faandd_reader-181717?logo=github)](https://github.com/ohara-lab-su/aandd_reader/)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/aandd_reader/en/)
[![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/index.en.html)

## Information

- FX-200i balance
- https://www.aandd.co.jp/pdf_storage/manual/balance/m_fzi_fxi_fziwp_fxiwp.pdf

- USB-to-serial converter
  - RS-USB602F
  - https://www.ratocsystems.com/products/rs232c/
  - RATOC Systems, Inc.
    - Windows driver
    - https://www.ratocsystems.com/dlsoft/dlsoft_rs232c/dlsoft_232cusb/usb602f_win/

## Installation

```sh
pip install aandd-reader
```

## DeviceProxy Factory

Remote measurements can use ese774 (REST) or gRPC. Select the registration
import and device name that match the running server.

| Transport | Registration import | Device name | Default mode |
| --- | --- | --- | --- |
| ese774 | `import aandd_reader.server_fastapi` | `AanddReader` | Asynchronous |
| gRPC | `import aandd_reader.server_grpc` | `AanddReaderGrpc` | Synchronous |

This example measures over ese774. Place the connection YAML next to the
script. See the [user guide][guide] for server startup and a measurement example
with transport selection.

```python
import asyncio
import logging
from pathlib import Path

from aandd_reader.config import Config
# from aandd_reader.server_fastapi.clients import AsyncAanddReaderClient
import aandd_reader.server_fastapi
from device_proxy_factory import DeviceProxy
from x_logger import XLogger

logging.getLogger("httpx").setLevel(logging.WARNING)


async def main():
    config = Config(Path(__file__).resolve().with_name("config_aandd2_server4.yaml"))
    logger = XLogger(log_level="info", logger_name=config.CLIENT_LOGGER_NAME)
    # client = AsyncAanddReaderClient(config=Config, logger=logger)
    client = DeviceProxy("AanddReader", config=config, logger=logger)

    ret = await client.meas()
    logger.info(ret)


if __name__ == "__main__":
    asyncio.run(main())
```

The current working tree includes Factory support. Its availability in a
published `aandd-reader` release is unverified. An installation of this code
includes both transport frameworks and `device-proxy-factory>=0.0.2` as
dependencies. The public index currently lists Factory releases through 0.0.1.
[Factory release files][factory]

After installing a compatible release, use the same Python as your IDE to
update completion once.

```sh
python -m aandd_reader.install-pyi
```

This command updates the A&D balance types and preserves other device types.
Installation and application startup do not run it automatically. Run it again
after updating Factory or changing A&D registrations or the public API.

[guide]: https://ohara-lab-su.github.io/aandd_reader/en/tutorials/intro.html
[factory]: https://pypi.org/simple/device-proxy-factory/

## Author
- Kengo NAKADA
