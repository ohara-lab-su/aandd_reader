# AAndD_Reader

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://github.com/ohara-lab-su/aandd_reader/blob/main/README.md)
[![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://github.com/ohara-lab-su/aandd_reader/blob/main/README.ja.md)

[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Faandd_reader-181717?logo=github)](https://github.com/ohara-lab-su/aandd_reader/)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/aandd_reader/en/)
[![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/index.en.html)

Control an A&D FX-200i balance from Python over a serial connection or use
the shared DeviceProxy Factory in v0.2.18 for remote measurements. If you import
individual modules directly, see the [changelog](CHANGELOG.md).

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
    # client = AsyncAanddReaderClient(config=config, logger=logger)
    client = DeviceProxy("AanddReader", config=config, logger=logger)

    ret = await client.meas()
    logger.info(ret)


if __name__ == "__main__":
    asyncio.run(main())
```

`aandd-reader` v0.2.18 includes `install-pyi.py` for IDE completion and installs
`device-proxy-factory>=0.0.2`, `ese774-frame>=0.6.2`, and `grpc-frame>=0.6.3`
as dependencies.

### IDE completion

Using the same Python interpreter as your IDE, run **one** of the following
commands once.

**For the installed package**, run the module from a directory where Python
can import `aandd_reader`, such as the repository root.

```sh
python -m aandd_reader.install-pyi
```

**For a local source checkout**, change to `src/aandd_reader/` in the
repository and run the script directly.

```sh
python ./install-pyi.py
```

Both methods update the types for A&D balance registration names and aliases
and preserve other device types. Neither pip nor application startup runs the
update automatically. Run it again after updating Factory or changing the
A&D registrations or public API.

[guide]: https://ohara-lab-su.github.io/aandd_reader/en/tutorials/intro.html

## Author
- Kengo NAKADA
- Koji OHARA (ohara@mat.shimane-u.ac.jp)
