#!/usr/bin/env python
# -*- coding: utf-8 -*-
# modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp)


import pathlib
import grpc_frame
from grpc_frame.make_pyi import generate_client_pyi
from grpc_frame.make_pyi_device_proxy import make_pyi_device_proxy

from aandd_reader import server_grpc


def main() -> None:
    # 現在のディレクトリ
    base = pathlib.Path(__file__).resolve().parent

    # Package 内の GrpcFrame の場所
    grpc_base = pathlib.Path(grpc_frame.__file__).resolve().parent

    # sync
    out = base / "sync_client.pyi"

    generate_client_pyi(
        ### client
        client_py=base / "sync_client.py",
        client_class="AanddReaderGrpcClient",
        ### Ctrl
        ctrl_py=base / "../aandd_reader.py",
        ctrl_class="AanddReader",
        ### Grpc
        base_py=grpc_base / "grpc_client.py",
        base_class="GrpcClient",
        ### Output
        out_path=out,
        ctrl_async=False,
    )

    # async
    out_async = base / "async_client.pyi"

    generate_client_pyi(
        ### client
        client_py=base / "async_client.py",
        client_class="AsyncAanddReaderGrpcClient",
        ### Ctrl
        ctrl_py=base / "../aandd_reader.py",
        ctrl_class="AanddReader",
        ### Grpc
        base_py=grpc_base / "grpc_client.py",
        base_class="GrpcClient",
        ### Output
        out_path=out_async,
        ctrl_async=True,
    )

    make_pyi_device_proxy(
        filename=str(base / "__init__.pyi"),
        import_lines=[
            "from .async_client import AsyncAanddReaderGrpcClient as AsyncAanddReaderGrpcClient",
            "from .sync_client import AanddReaderGrpcClient as AanddReaderGrpcClient",
            "from .server import aandd_reader_server as aandd_reader_server",
            "DEVICE_PROXY_NAME: Literal[\"AanddReaderGrpc\"]",
        ],
        device_class=server_grpc.DEVICE_PROXY_NAME,
        sync_client_class_name="AanddReaderGrpcClient",
        async_client_class_name="AsyncAanddReaderGrpcClient",
        all_names=server_grpc.__all__,
    )


if __name__ == "__main__":
    main()
