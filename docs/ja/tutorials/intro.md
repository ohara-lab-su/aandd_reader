# チュートリアル

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://ohara-lab-su.github.io/aandd_reader/en/tutorials/intro.html) [![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://ohara-lab-su.github.io/aandd_reader/ja/tutorials/intro.html)
[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Faandd_reader-181717?logo=github)](https://github.com/ohara-lab-su/aandd_reader/) [![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/aandd_reader/ja/) [![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/)

A&D 電子天秤の計量は、シリアル直結、ese774（REST）、gRPC で行えます。
遠隔で使う場合は、電子天秤を接続した装置 PC で対応するサーバーを起動します。

## セットアップ

基本の導入は `pip install aandd-reader` です。Factory に対応した版は、
`device-proxy-factory>=0.0.2`、`ese774-frame>=0.6.2`、
`grpc-frame>=0.6.3` を依存関係として導入します。今回の作業ツリーには
対応コードが含まれています。Factory 0.0.2 と A&D 側の対応版の公開配布は
未確認です。[Factory の公開配布一覧][factory]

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

### IDE の補完

対応版の導入後、IDE と同じ Python で一度実行します。

```sh
python -m aandd_reader.install-pyi
```

このコマンドは A&D の登録名と別名の型を更新し、他の機器の型を保持します。
パッケージ導入時やクライアント起動時には自動実行されません。
Factory を更新した場合や、A&D の登録・公開 API が変わった場合に再実行します。

IDE で、`DeviceProxy("AanddReader")` が `AsyncAanddReaderClient`、
`async_mode=False` を指定すると `SyncAanddReaderClient` になることを確認できます。
`DeviceProxy("AanddReaderGrpc")` の既定は `AanddReaderGrpcClient` で、
`async_mode=True` では `AsyncAanddReaderGrpcClient` になります。
`install-pyi` が見つからない場合は同梱されている `aandd-reader` の版を、
`update_device_stub` が見つからない場合は Factory の版を、IDE が使う Python で
`python -m pip show aandd-reader device-proxy-factory` により確認してください。
機器操作は [API リファレンス](../api/modules.rst) を参照してください。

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
[factory]: https://pypi.org/simple/device-proxy-factory/

## 作者
- Kengo NAKADA
