# Tutorial

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://ohara-lab-su.github.io/aandd_reader/en/tutorials/intro.html) [![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://ohara-lab-su.github.io/aandd_reader/ja/tutorials/intro.html)
[![GitHub](https://img.shields.io/badge/GitHub-ohara--lab--su%2Faandd_reader-181717?logo=github)](https://github.com/ohara-lab-su/aandd_reader/) [![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Documentation-222222?logo=githubpages&logoColor=white)](https://ohara-lab-su.github.io/aandd_reader/en/) [![Ohara Lab](https://img.shields.io/badge/Ohara%20Lab-Home-4B5563?logo=homeassistant&logoColor=white)](https://ohara-lab-su.github.io/index.en.html)

An A&D balance can measure over a direct serial connection, ese774 (REST), or
gRPC. For remote use, start the matching server on the computer connected to
the balance.

## Setup

Install the package with `pip install aandd-reader`.
`aandd-reader` v0.2.18 includes `install-pyi.py` for IDE completion and installs
`device-proxy-factory>=0.0.2`, `ese774-frame>=0.6.2`, and `grpc-frame>=0.6.3`
as dependencies.

Keep the server scripts and their YAML files together in the [examples
directory][examples]. Check `SERVER_IP` and the matching `FASTAPI_PORT` or
`GRPC_PORT` in the selected YAML file. Set the serial port for the server
computer as well. The ese774 server example reads `DEVICE_PORT` from YAML.
The gRPC example reads `DEVICE_PORT` from the script.

| Transport | Server example | Example configuration |
| --- | --- | --- |
| ese774 | `python examples/fastapi_server.py` | `config_aandd2_server4.yaml` |
| gRPC | `python examples/grpc_server.py` | `config_aandd1_server1.yaml` |

Run one server that owns the balance's serial port.

## DeviceProxy Factory

Set `TRANSPORT` to `"ese774"` or `"grpc"` in
`examples/fastapi_device_proxy.py`. Select the existing YAML file for the
balance served by the running server. Both modes measure with
`await client.meas()`.

```sh
python examples/fastapi_device_proxy.py
```

| Transport | Registration import | Device name | Client mode |
| --- | --- | --- | --- |
| ese774 | `import aandd_reader.server_fastapi` | `AanddReader` | Async by default. Use `async_mode=False` for sync. |
| gRPC | `import aandd_reader.server_grpc` | `AanddReaderGrpc` | Sync by default. Use `async_mode=True` for async. |

`async_mode` selects how the client receives the result. See
`examples/grpc_client_meas.py` for a synchronous example and
`examples/grpc_client_meas_async.py` and `examples/fastapi_client.py` for
asynchronous examples. The existing ese774 aliases `aandd`, `AandDReader`, and
`aandd_reader` are also available.

The synchronous ese774 client reads `SERVER_PORT` when given `config=`.
The example YAML uses `FASTAPI_PORT`, so omit `config=` and pass the address
and port directly. This example assumes the registration import, `config`,
and `logger` are ready.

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

The IDE should infer `AsyncAanddReaderClient` from
`DeviceProxy("AanddReader")` and `SyncAanddReaderClient` when
`async_mode=False`. For `DeviceProxy("AanddReaderGrpc")`, the default is
`AanddReaderGrpcClient`. With `async_mode=True`, the result type is
`AsyncAanddReaderGrpcClient`. If `install-pyi` or `update_device_stub` is
missing, use `python -m pip show aandd-reader device-proxy-factory` with the
IDE's interpreter to check the installed versions. See the
[API reference](../api/modules.rst) for device operations.

## Upgrading to v0.2.18

Replace direct imports from the old modules with the public imports below.
Programs already importing these names from the public packages need no changes.

| Old module | Public package | Class or function to import |
| --- | --- | --- |
| `aandd_reader_grpc_client` | `aandd_reader.server_grpc` | `AanddReaderGrpcClient` |
| `async_aandd_reader_grpc_client` | `aandd_reader.server_grpc` | `AsyncAanddReaderGrpcClient` |
| `aandd_reader_grpc_server` | `aandd_reader.server_grpc` | `aandd_reader_server` |
| `async_aandd_reader_client` | `aandd_reader.server_fastapi` | `AsyncAanddReaderClient` |
| `sync_aandd_reader_client` | `aandd_reader.server_fastapi` | `SyncAanddReaderClient` |
| `aandd_reader_router` | `aandd_reader.server_fastapi` | `AanddReaderRouter` |

The removed `SyncAanddReaderGrpcClient` ignored `config` when selecting the
endpoint. Use `AanddReaderGrpcClient` for direct synchronous calls.
Passing `config` gives its `SERVER_IP` and
`GRPC_PORT` priority. Omit `config` to specify the address and port directly.

## Weight event subscriptions

`examples/grpc_client_stream_event.py` sets a weight threshold in grams,
starts measurement streaming, and receives one event that meets the
threshold. It then calls `stream_stop()` to stop measurement streaming on
the device. Event subscriptions use gRPC. The ese774 API defined in
`spec_ctrl.py` exposes measurement, status, unit, and serial number, as well
as zero reset and measurement mode queries and settings.

## Direct serial connection

[try/meas.py][direct] shows direct control on the device computer.
Open the balance with `AanddReader(port=..., logger=...)` and call `meas()`
to measure.

[examples]: https://github.com/ohara-lab-su/aandd_reader/tree/main/examples
[direct]: https://github.com/ohara-lab-su/aandd_reader/blob/main/try/meas.py

## Author
- Kengo NAKADA
