# CHANGELOG

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://github.com/ohara-lab-su/aandd_reader/blob/main/CHANGELOG.md)
[![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://github.com/ohara-lab-su/aandd_reader/blob/main/CHANGELOG.ja.md)

[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Faandd_reader-181717?logo=github)](https://github.com/ohara-lab-su/aandd_reader/)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/aandd_reader/ja/)
[![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/)

## v0.2.22 (2026-12-31)

- 直前の24時間に行った一連の修正に致命的な不具合が多数見つかったため、
  v0.2.21 の変更を取り消し、ストリームの初回値を待つ時間の選択と FastAPI の
  型情報生成で使う探索を v0.2.20 の実装に戻しました。
  [v0.2.21 の変更](https://github.com/ohara-lab-su/aandd_reader/pull/47)を取り込む直前の `main` と、
  [復元版 v0.2.22](https://github.com/ohara-lab-su/aandd_reader/pull/48) の差は、
  `pyproject.toml` の版番号と変更履歴だけです。v0.2.21 のタグも残しました。
  <!-- modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp) -->

## v0.2.21 (2026-12-31)

- ストリームの初回値を待つ時間の選択と、FastAPI の型情報生成で使う探索を
  明示的な分岐・反復に書き換えました。待機時間と既存の型情報を使った生成結果が
  v0.2.20 と一致することを確認しました。
  <!-- modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp) -->

## v0.2.20 (2026-12-22)

- Python ファイルを直接実行するときに、`python` で選ばれた Python を使う。
  <!-- modified by Kengo NAKADA (kengo.nakada@gmail.com) -->

## v0.2.19 (2026-12-22)

- パッケージの `__version__` と `version.py` の `version()` で、
  インストールした配布物の版を取得できる。版番号は pyproject.toml で管理する。
  <!-- modified by Kengo NAKADA (kengo.nakada@gmail.com) -->

## v0.2.18

### gRPC クライアントの修正

- 同期版は `SyncGrpcClient` を継承し、非同期版は `AsyncGrpcClient` に
  メソッドの非同期化を任せるようにしました。天秤本体の計量処理は変わりません。
- 旧 `SyncAanddReaderGrpcClient` は受け取った `config` を親クラスに渡していませんでした。
  移行先の `AanddReaderGrpcClient` は `config` の `SERVER_IP` と `GRPC_PORT` を
  優先します。接続先を直接指定するときは `config` を省略してください。

### 遠隔計量と型補完

- 共通の `device_proxy_factory.DeviceProxy` で ese774（REST）と gRPC を選べます。
  `AanddReader` は非同期、`AanddReaderGrpc` は同期が既定です。
  `examples/fastapi_device_proxy.py` では `TRANSPORT` で方式を切り替え、
  どちらでも `await client.meas()` を使えます。重量イベントの購読は gRPC 専用です。
- `aandd_reader.server_fastapi` からの `DeviceProxy` の import と
  別名 `aandd`、`AandDReader`、`aandd_reader` を維持しました。
- 型宣言と補完更新用のスクリプトを同梱しました。更新後は IDE と同じ Python で
  `python -m aandd_reader.install-pyi` を一度実行してください。

### 既存プログラムの移行

- 旧モジュールを直接 import している場合は、gRPC では
  `aandd_reader.server_grpc`、ese774 では `aandd_reader.server_fastapi` から
  クラスや関数を import してください。削除された `SyncAanddReaderGrpcClient` の
  代わりに `AanddReaderGrpcClient` を使います。
- ese774 同期版の `config=` は従来どおり `SERVER_PORT` を参照します。
  サンプル YAML では `server_ip=config.SERVER_IP` と
  `server_port=config.FASTAPI_PORT` を渡し、`config=` は省略してください。
  [利用ガイド](https://ohara-lab-su.github.io/aandd_reader/ja/tutorials/intro.html)に移行例があります。

### 配布とドキュメント

- `device-proxy-factory>=0.0.2`、`ese774-frame>=0.6.2`、`grpc-frame>=0.6.3` を
  必須依存に追加しました。Python の指定は引き続き 3.8 以上です。
- `py.typed` と `.pyi` を配布対象に含め、gRPC の同期・非同期クライアントで
  接続状態の確認やイベント購読などの型情報を補いました。
- サーバーとクライアントの例では、スクリプトと同じ場所の YAML から
  `Config` インスタンスを作成します。日英の利用ガイドと API リファレンスを
  GitHub Pages のビルド時に生成するようにしました。
- 旧 ese774 生成スクリプトとシリアル通信の試行例で、Python 3.8 でも評価できる
  `typing.List` と `typing.Optional` に型注釈を変更しました。

## v0.2.17

- タグは v0.2.16 と同じコミットを指し、差分はありません。
  `pyproject.toml` の版も `0.2.16` です。

## v0.2.16

- 英語版 README と日英の切り替えリンクを追加しました。

## v0.2.15

- 配布名を `aand_reader` から `aandd-reader` に変更しました。
  Python の import 名は `aandd_reader` です。

## 2026.10.09 v0.2.14, nakada

- DeviceProxy 型で使えるように改修

## 2026.06.27 v0.2.13, nakada

**ese774_frame v0.4.20** 以降がマスト

- DeviceProxy 対応に合わせて make.py を更新
- server_fastapi/__init__.py の自動生成に対応
- server_fastapi/__init__.pyi の自動生成に対応
- DeviceProxy 登録コードを make.py から生成する方式へ変更
- pyi 生成処理を見直し、既存の補正・コード挿入機能を維持したまま DeviceProxy 対応を追加
- フレームとの分離性を維持した生成構造へ整理

## 2026.05.13 v0.2.12, nakada (test DeviceProxy)

**ese774_frame v0.4.20** 以降がマスト

- DeviceProxy のテスト
- __init__ 関係の修正
- DeviceProxy サンプル追加

## 2026.05.13 v0.2.11, nakada

**ese774_frame v0.4.20** 以降がマスト

config のパス設定を新しい方式(cobotta2 v0.13.8)
に合わせる

## 2026.05.13 v0.2.11, nakada

**ese774_frame v0.4.20** 以降がマスト

```__ini__.py``` において、```DeviceProxy``` への register を追加

## 2026.03.15 v0.2.10, nakada

- ドキュメント整備
- 出張前 FINALバージョン(2026.03.15)

## 2026.03.09 v0.2.9, nakada

ドキュメント整備

## 2026.02.27 v0.2.8, nakada

名前空間とリポジトリ名を変更・調整

- 旧: fastapi_frame
- 新: ese774_frame

調整パッケージ

- ese774_frame: 0.4.13
- cobotta2: 0.10.3
- cobotta2_client: 0.1.0
- aandd_reader: 0.2.8

## 2026.02.04 v0.2.7, nakada

server.py
少しでも巡回インポートが起こるケースを潰すために、ctrl系とサーバー系のルートを別にする

## 2026.02.04 v0.2.6, nakada

差分

## 2026.02.04 v0.2.5, nakada

差分

## 2026.02.04 v0.2.4, nakada

- async 対応版

## 2026.02.04 v0.2.3, nakada

- server/start (example側) script のバグ修正
- client 側に追加している trigger モードなどの機能を
prepared に反映してたものを　example についか

## 2026.02.04 v0.2.2, nakada

若干のバグ修正/トリガー機能(閾値判定)の拡張（使うのに利便性を伴った改修）

- Evnet 機能の追加修正
  - 閾値判定に使う値を平均使うか？(その時の平均のウィンドウ幅)
  - ST 値を判定に使うか？
  - raw 値で判定するか？
  - 閾値判定を上下どちらでも
- これらのイベント機能および onece などの制御を client 側の prepared にまとめた。

## 2026.02.04 v0.2.1, nakada

bugfix

## 2026.02.04 v0.2.0, nakada

- aandd_reader.py (v0.2.0)
- gRPC_frame.py (v0.4.4)

修正内容

- Event モードの動作テストおよびそれ位対して若干の改修
- 天秤側の動作モードを少し勘違いしていたのを修正(基本クラスの修正) <- これが v0.2.0 へのバージョン変更の理由
- make_pyi.py 修正(dispatchされる継承元と継承先)
- stream モード中に(スレッド動作中に) meas()をうごかしたときは、インスタンス変数値をとる
  - インスタンス変数は readline でストリームの値を取得し続けいる

## 2026.02.04 v0.1.1, nakada, (gRPC 利用モードの実装)

- bugfix
  - grpc_client_stream_event.py
    - イベントを実際に使ったストリーム利用例
  - aandd_reader.py
    - デバイス制御(ストレームモードを使える形に整備)
    - そのほか細かくないバグ(バージョンごとに変えたことの不整合)修正
    - スレッドとEventフラグ周りの整理と一緒にメソッド周りを整理
  - aandd_reader_grpc_client.py

## 2026.02.04 v0.1.0, nakada, (gRPC 利用モードの実装)

- stream未テスト,watch 昨日は削除済み
- new pyi 作成はテスト済み

**gRPC frame の joypad 以外の利用**

- 基本利用: テストOK
- event は gRPC を用いて再度実装やり直し中


## 2026.02.04 v0.0.6, nakada (stream未テスト, pyi はテスト済み)

- `.pyi` が実装ファイルを隠す仕様により、
  `AsyncAanddReaderClient` 側でオーバーライド・追加している
  - `start_watch_listener`
  - `stop_watch_listener`
  などの **stream / watch 補助メソッドが存在しない扱いになる問題を修正**。

## 2026.02.03 v0.0.5, nakada

alpha版(正式に使える形になってない)

- stream モードで動作する スレッド型
  - client から longpolling されて
  - 重さが閾値を超えたら client 側で好きな実行が可能にする


## 2026.01.27 v0.0.4, nakada

- bugfix
- reset fnc

## 2025.10.16 v0.0.3, nakada

- added sphinx module (project.toml)

## 2025.09.1 v0.0.2, nakada

- fix toml

## 2025.07.29 v0.0.1, nakada

namespace 調整

## 2025.07.29 v0.0.0, nakada

- 暫定リリース(FastAPI / local)
