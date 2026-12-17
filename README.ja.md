# AAndD_Reader

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://github.com/ohara-lab-su/aandd_reader/blob/main/README.md)
[![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://github.com/ohara-lab-su/aandd_reader/blob/main/README.ja.md)

[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Faandd_reader-181717?logo=github)](https://github.com/ohara-lab-su/aandd_reader/)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/aandd_reader/ja/)
[![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/)


## info

- FX-200i 天秤
- https://www.aandd.co.jp/pdf_storage/manual/balance/m_fzi_fxi_fziwp_fxiwp.pdf

- USB シリアルコンバータ
  - RS-USB602F
  - https://www.ratocsystems.com/products/rs232c/
  - RATOC Systems, Inc
    - windows-driver
    - https://www.ratocsystems.com/dlsoft/dlsoft_rs232c/dlsoft_232cusb/usb602f_win/

## インストール

```sh
pip install aandd-reader
```

## DeviceProxy Factory

遠隔計量は ese774（REST）と gRPC から選べます。接続先で稼働している
サーバーに合わせて、サンプルの登録用 import と登録名を選びます。

| 通信方式 | 登録用 import | 登録名 | 既定 |
| --- | --- | --- | --- |
| ese774 | `import aandd_reader.server_fastapi` | `AanddReader` | 非同期 |
| gRPC | `import aandd_reader.server_grpc` | `AanddReaderGrpc` | 同期 |

以下は ese774 で計量する例です。接続先の YAML をスクリプトと同じ場所に置きます。
サーバーの起動と方式を切り替える例は [利用ガイド][guide] を参照してください。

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

Factory 対応は今回の作業ツリーに含まれ、PyPI 配布版への反映は未確認です。
対応版の導入時は `device-proxy-factory>=0.0.2` と両通信フレームが
依存として導入されます。現在の公開インデックスで確認できた Factory は
0.0.1 までです。[Factory の公開配布一覧][factory]

IDE と同じ Python で、導入後に補完を一度更新します。

```sh
python -m aandd_reader.install-pyi
```

このコマンドは A&D 電子天秤の登録名に対応する型を更新し、他の機器の型を
保持します。パッケージの導入時やプログラム起動時には自動実行されません。
Factory を更新した場合や A&D の登録・公開 API が変わった場合に再実行します。

[guide]: https://ohara-lab-su.github.io/aandd_reader/ja/tutorials/intro.html
[factory]: https://pypi.org/simple/device-proxy-factory/

## 作者
- Kengo NAKADA
