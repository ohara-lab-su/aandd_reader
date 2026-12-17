"""実行中の Python に A&D 電子天秤の Factory 補完を追加する。"""

from device_proxy_factory.make_pyi import update_device_stub
from ese774_frame.clients.device_proxy import get_device_proxy_entry as get_ese774_entry
from grpc_frame.device_proxy import get_device_proxy_entry as get_grpc_entry

from aandd_reader import server_fastapi, server_grpc


def main() -> None:
    """機器パッケージの両方の登録を読み、実機接続なしで型を更新する。"""
    for name in [server_fastapi.DEVICE_PROXY_NAME, *server_fastapi.DEVICE_PROXY_ALIASES]:
        update_device_stub(name, get_ese774_entry(name))

    name = server_grpc.DEVICE_PROXY_NAME
    update_device_stub(name, get_grpc_entry(name))


if __name__ == "__main__":
    main()
