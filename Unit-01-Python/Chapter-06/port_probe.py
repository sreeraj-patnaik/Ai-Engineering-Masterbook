"""Demonstrate a local port conflict without touching anybody else's listener."""
import socket

with socket.socket() as listener:
    listener.bind(("127.0.0.1", 0))
    listener.listen()
    with socket.socket() as other:
        try:
            other.bind(listener.getsockname())
        except OSError as exc:
            print("second bind failed:", exc.errno)
        else:
            raise RuntimeError("expected a busy port")
        other.bind(("127.0.0.1", 0))
        print("alternative port:", other.getsockname()[1])
