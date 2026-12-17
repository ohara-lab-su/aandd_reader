# チュートリアル

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://ohara-lab-su.github.io/aandd_reader/en/tutorials/intro.html) [![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://ohara-lab-su.github.io/aandd_reader/ja/tutorials/intro.html)
[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Faandd_reader-181717?logo=github)](https://github.com/ohara-lab-su/aandd_reader/) [![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/aandd_reader/ja/) [![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/)

A&D 電子天秤の計量は、シリアル直結、ese774（REST）、gRPC で行えます。
遠隔で使う場合は、電子天秤を接続した装置 PC で対応するサーバーを起動します。

## セットアップ

基本の導入は `pip install aandd-reader` です。
`aandd-reader` v0.2.18 は補完更新用の `install-pyi.py` を同梱し、
`device-proxy-factory>=0.0.2`、`ese774-frame>=0.6.2`、
`grpc-frame>=0.6.3` を依存関係として導入します。

[リポジトリの examples][examples] にあるサーバー例と YAML を同じ場所に置きます。
使用する YAML の `SERVER_IP` と `FASTAPI_PORT` または `GRPC_PORT` を確認します。
シリアルポートも装置 PC に合わせます。ese774 サーバー例は YAML の
`DEVICE_PORT` を使います。gRPC サーバー例はスクリプト内の `DEVICE_PORT`
を使います。

| 方式 | サーバー例 | サンプルの設定 |
| --- | --- | --- |
| ese774 | `python examples/fastapi_server.py` | `config_aandd2_server4.yaml` |
| gRPC | `python examples/grpc_server.py` | `config_aandd1_server1.yaml` |

同じ天秤のシリアルポートを開くサーバーは一つ選んで起動します。

## DeviceProxy Factory

`examples/fastapi_device_proxy.py` の `TRANSPORT` を `"ese774"` または
`"grpc"` に設定します。スクリプトで読み込む既存 YAML を、起動したサーバーと
同じ天秤の接続先に合わせます。どちらも `await client.meas()` で計量します。

```sh
python examples/fastapi_device_proxy.py
```

| 方式 | 登録用 import | 登録名 | 同期・非同期の指定 |
| --- | --- | --- | --- |
| ese774 | `import aandd_reader.server_fastapi` | `AanddReader` | 非同期が既定。同期なら `async_mode=False` |
| gRPC | `import aandd_reader.server_grpc` | `AanddReaderGrpc` | 同期が既定。非同期なら `async_mode=True` |

`async_mode` はクライアントで結果を受け取る方法を指定します。同期の例は
`examples/grpc_client_meas.py`、非同期の例は
`examples/grpc_client_meas_async.py` と `examples/fastapi_client.py` にあります。
ese774 の既存の別名 `aandd`、`AandDReader`、`aandd_reader` も使用できます。

同期版に `config=` を渡すと `SERVER_PORT` を参照します。サンプル YAML は
`FASTAPI_PORT` を使うため、`config=` を省略して次のように指定します。
登録用 import、`config`、`logger` は準備済みとします。

```python
from device_proxy_factory import DeviceProxy

client = DeviceProxy(
    "AanddReader",
    server_ip=config.SERVER_IP,
    server_port=config.FASTAPI_PORT,
    logger=logger,
    async_mode=False,
)
logger.info(client.meas())
```

### IDE の補完

IDE と同じ Python で、次の**どちらか一方**を一度実行します。

**インストールしたパッケージを使う場合**は、`aandd_reader` を import できる
場所（リポジトリのルートなど）で実行します。

```sh
python -m aandd_reader.install-pyi
```

**手元のソースを使う場合**は、リポジトリの `src/aandd_reader/` に移動し、
そこにあるスクリプトを直接実行します。

```sh
python ./install-pyi.py
```

どちらの方法でも、A&D 電子天秤の登録名と別名に対応する型を更新し、
他の機器の型は保持します。pip による導入時やプログラムの起動時には
自動実行されません。Factory を更新した場合や A&D の登録・公開 API が
変わった場合に再実行します。

IDE で、`DeviceProxy("AanddReader")` が `AsyncAanddReaderClient`、
`async_mode=False` を指定すると `SyncAanddReaderClient` になることを確認できます。
`DeviceProxy("AanddReaderGrpc")` の既定は `AanddReaderGrpcClient` で、
`async_mode=True` では `AsyncAanddReaderGrpcClient` になります。
`install-pyi` が見つからない場合は同梱されている `aandd-reader` の版を、
`update_device_stub` が見つからない場合は Factory の版を、IDE が使う Python で
`python -m pip show aandd-reader device-proxy-factory` により確認してください。
機器操作は [API リファレンス](../api/modules.rst) を参照してください。

## v0.2.18 への移行

以下の旧モジュールを直接 import している場合は、表の公開入口に切り替えます。
すでに公開入口から同じクラスや関数を import している場合は変更不要です。

| 旧モジュール名 | 公開入口 | import するクラス・関数 |
| --- | --- | --- |
| `aandd_reader_grpc_client` | `aandd_reader.server_grpc` | `AanddReaderGrpcClient` |
| `async_aandd_reader_grpc_client` | `aandd_reader.server_grpc` | `AsyncAanddReaderGrpcClient` |
| `aandd_reader_grpc_server` | `aandd_reader.server_grpc` | `aandd_reader_server` |
| `async_aandd_reader_client` | `aandd_reader.server_fastapi` | `AsyncAanddReaderClient` |
| `sync_aandd_reader_client` | `aandd_reader.server_fastapi` | `SyncAanddReaderClient` |
| `aandd_reader_router` | `aandd_reader.server_fastapi` | `AanddReaderRouter` |

旧 `SyncAanddReaderGrpcClient` は `config` を受け取っても接続先に反映していませんでした。
このクラスは削除されました。同期版の直接生成には
`AanddReaderGrpcClient` を使います。`config` を渡すと `SERVER_IP` と
`GRPC_PORT` が優先されるため、接続先を直接指定するときは `config` を省略します。

## 重量イベントの購読

`examples/grpc_client_stream_event.py` は、重量しきい値をグラム単位で指定し、
測定ストリームを開始して、条件を満たしたイベントを一件受信します。
受信後は `stream_stop()` を呼び、装置側の測定ストリームを停止します。
イベント購読には gRPC を使います。ese774 は `spec_ctrl.py` で定義された
計量、状態・単位・製造番号の取得、ゼロリセット、測定モードの取得・設定を公開します。

## シリアル直結

装置 PC から直接操作する例は [try/meas.py][direct] にあります。
`AanddReader(port=..., logger=...)` で天秤を開き、`meas()` で計量します。

[examples]: https://github.com/ohara-lab-su/aandd_reader/tree/main/examples
[direct]: https://github.com/ohara-lab-su/aandd_reader/blob/main/try/meas.py

## 作者
- Kengo NAKADA
