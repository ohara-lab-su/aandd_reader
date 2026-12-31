# CHANGELOG

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://github.com/ohara-lab-su/aandd_reader/blob/main/CHANGELOG.md)
[![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://github.com/ohara-lab-su/aandd_reader/blob/main/CHANGELOG.ja.md)

[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Faandd_reader-181717?logo=github)](https://github.com/ohara-lab-su/aandd_reader/)
[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/aandd_reader/en/)
[![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/index.en.html)

## v0.2.22 (2026-12-31)

- Because numerous critical bugs were found in the changes made over the preceding
  24 hours, this release reverts
  the v0.2.21 changes to the initial stream timeout and the search
  used to generate FastAPI type information. Both use the v0.2.20
  implementation again.
  The only differences between `main` just before the [v0.2.21](https://github.com/ohara-lab-su/aandd_reader/pull/47)
  update and the [v0.2.22 rollback](https://github.com/ohara-lab-su/aandd_reader/pull/48) are the version
  in `pyproject.toml` and the changelogs. The v0.2.21 tag remains in place.
  <!-- modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp) -->

## v0.2.21 (2026-12-31)

- Use explicit branching for the initial stream wait and explicit loops
  when generating FastAPI type information. The wait values and output
  from processing the existing type stubs matched v0.2.20.
  <!-- modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp) -->

## v0.2.20 (2026-12-22)

- Use the Python selected by `python` when running Python files directly.
  <!-- modified by Kengo NAKADA (kengo.nakada@gmail.com) -->

## v0.2.19 (2026-12-22)

- Exposed the installed distribution version through the package
  `__version__` and `version.py`'s `version()`. Manage the version in
  pyproject.toml.
  <!-- modified by Kengo NAKADA (kengo.nakada@gmail.com) -->

## v0.2.18

### gRPC client fixes

- The synchronous client now inherits from `SyncGrpcClient`. The asynchronous
  client leaves method wrapping to `AsyncGrpcClient`. Measurement logic on the
  balance host is unchanged.
- The old `SyncAanddReaderGrpcClient` accepted `config` but never passed it to
  its parent. Its replacement, `AanddReaderGrpcClient`, gives `SERVER_IP` and
  `GRPC_PORT` from `config` priority. Omit `config` to set the endpoint directly.

### Remote measurement and IDE completion

- Use `device_proxy_factory.DeviceProxy` for both ese774 (REST) and gRPC.
  `AanddReader` defaults to asynchronous calls and `AanddReaderGrpc` to
  synchronous calls. Set `TRANSPORT` in `examples/fastapi_device_proxy.py` to
  use `await client.meas()` with either transport. Weight events require gRPC.
- The `DeviceProxy` import from `aandd_reader.server_fastapi` and the aliases
  `aandd`, `AandDReader`, and `aandd_reader` remain available.
- The package includes type stubs and a completion update script. After
  upgrading, run `python -m aandd_reader.install-pyi` once with the Python
  interpreter used by your IDE.

### Migrating existing programs

- Replace direct imports from the old modules with imports from
  `aandd_reader.server_grpc` for gRPC and `aandd_reader.server_fastapi` for
  ese774. Use `AanddReaderGrpcClient` in place of the removed
  `SyncAanddReaderGrpcClient`.
- The synchronous ese774 client still reads `SERVER_PORT` when given `config=`.
  With the example YAML, omit `config=` and pass `server_ip=config.SERVER_IP`
  and `server_port=config.FASTAPI_PORT`. See the
  [user guide](https://ohara-lab-su.github.io/aandd_reader/en/tutorials/intro.html)
  for migration examples.

### Packaging and documentation

- Added required dependencies on `device-proxy-factory>=0.0.2`,
  `ese774-frame>=0.6.2`, and `grpc-frame>=0.6.3`. The declared Python minimum
  remains 3.8.
- Included `py.typed` and `.pyi` files in the package data and added type
  information for connection checks and event subscriptions to both gRPC clients.
- Server and client examples now create a `Config` instance from a YAML file
  next to the script. The GitHub Pages build now generates the user guide and
  API reference for both English and Japanese.
- Updated annotations in the legacy ese774 generator and serial examples to
  use `typing.List` and `typing.Optional` for evaluation on Python 3.8.

## v0.2.17

- This tag points to the same commit as v0.2.16. The files are identical,
  including version `0.2.16` in `pyproject.toml`.

## v0.2.16

- Added an English README and language links.

## v0.2.15

- Changed the distribution name from `aand_reader` to `aandd-reader`.
  The Python import name remains `aandd_reader`.

## 2026.10.09 v0.2.14, nakada

- Updated the implementation to support the `DeviceProxy` type.

## 2026.06.27 v0.2.13, nakada

**Requires ese774_frame v0.4.20 or later.**

- Updated `make.py` for `DeviceProxy` support.
- Added automatic generation of `server_fastapi/__init__.py`.
- Added automatic generation of `server_fastapi/__init__.pyi`.
- Changed the approach so `make.py` generates the `DeviceProxy` registration code.
- Revised `.pyi` generation to support `DeviceProxy` while retaining existing correction and code-insertion features.
- Reorganized code generation to maintain separation from the framework.

## 2026.05.13 v0.2.12, nakada (DeviceProxy test)

**Requires ese774_frame v0.4.20 or later.**

- Tested `DeviceProxy`.
- Fixed `__init__`-related code.
- Added a `DeviceProxy` example.

## 2026.05.13 v0.2.11, nakada

**Requires ese774_frame v0.4.20 or later.**

- Updated configuration path handling to follow the new approach used by cobotta2 v0.13.8.

## 2026.05.13 v0.2.11, nakada

**Requires ese774_frame v0.4.20 or later.**

- Added `DeviceProxy` registration in `__ini__.py` (filename as written in the original changelog).

## 2026.03.15 v0.2.10, nakada

- Updated documentation.
- Final version before the business trip (2026-03-15).

## 2026.03.09 v0.2.9, nakada

- Updated documentation.

## 2026.02.27 v0.2.8, nakada

Renamed and adjusted the namespace and repository name:

- Previous: `fastapi_frame`
- New: `ese774_frame`

Related package versions:

- ese774_frame: 0.4.13
- cobotta2: 0.10.3
- cobotta2_client: 0.1.0
- aandd_reader: 0.2.8

## 2026.02.04 v0.2.7, nakada

- In `server.py`, separated the control-class and server import paths to reduce the possibility of circular imports.

## 2026.02.04 v0.2.6, nakada

- Changes (not specified in the original changelog).

## 2026.02.04 v0.2.5, nakada

- Changes (not specified in the original changelog).

## 2026.02.04 v0.2.4, nakada

- Added asynchronous support.

## 2026.02.04 v0.2.3, nakada

- Fixed bugs in the server/start scripts under `examples`.
- Moved client-side features such as trigger modes, previously reflected in `prepared`, into examples.

## 2026.02.04 v0.2.2, nakada

Minor bug fixes and improvements to trigger functionality (threshold detection) for easier use:

- Added and revised event functionality:
  - Select whether to use the mean for threshold detection, including the averaging window width.
  - Option to use the ST value for detection.
  - Option to use the raw value for detection.
  - Support threshold detection in either direction (above or below).
- Consolidated event features and controls such as `once` into client-side `prepared`.

## 2026.02.04 v0.2.1, nakada

- Bug fixes.

## 2026.02.04 v0.2.0, nakada

- `aandd_reader.py` (v0.2.0)
- `gRPC_frame.py` (v0.4.4)

Changes:

- Tested event mode and made minor adjustments.
- Corrected a misunderstanding of balance operating modes in the base control class; this was the reason for the version change to v0.2.0.
- Fixed `make_pyi.py` (the inheritance source and destination for dispatched methods).
- When `meas()` is called during streaming (while the worker thread is running), it reads the instance variable instead:
  - The instance variable is continuously updated with stream values obtained by `readline`.

## 2026.02.04 v0.1.1, nakada (gRPC mode implementation)

Bug fixes:

- `grpc_client_stream_event.py`: example of event-based stream use.
- `aandd_reader.py`:
  - Prepared the device control class for streaming mode.
  - Fixed other compatibility bugs introduced across versions.
  - Reorganized methods alongside thread and event-flag handling.
- `aandd_reader_grpc_client.py`.

## 2026.02.04 v0.1.0, nakada (gRPC mode implementation)

- Streaming untested; watch functionality had already been removed.
- New `.pyi` generation tested.

**Use of the gRPC framework beyond the joypad application:**

- Basic operation: tested successfully.
- Event handling: being reimplemented using gRPC.

## 2026.02.04 v0.0.6, nakada (streaming untested; .pyi tested)

- Fixed a problem where `.pyi` files hide implementation-file members from type checking, causing stream/watch helper methods overridden or added in `AsyncAanddReaderClient`—such as `start_watch_listener` and `stop_watch_listener`—to appear missing.

## 2026.02.03 v0.0.5, nakada

- Alpha release (not yet ready for regular use).
- Thread-based streaming mode:
  - The client uses long polling.
  - When the measured weight exceeds a threshold, a client-side action can be executed.

## 2026.01.27 v0.0.4, nakada

- Bug fixes.
- Reset function.

## 2025.10.16 v0.0.3, nakada

- Added Sphinx module (`project.toml`, as written in the original changelog).

## 2025.09.1 v0.0.2, nakada

- Fixed TOML.

## 2025.07.29 v0.0.1, nakada

- Adjusted namespace.

## 2025.07.29 v0.0.0, nakada

- Provisional release (FastAPI / local).
