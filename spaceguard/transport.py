"""Échange UDP local, port attribué par l'OS : aucun service externe."""
import socket

class LocalUDP:
    def __enter__(self):
        self.receiver = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.receiver.bind(("127.0.0.1", 0))
        self.receiver.settimeout(1.0)
        self.sender = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        return self

    def exchange(self, raw):
        self.sender.sendto(raw, self.receiver.getsockname())
        received, _ = self.receiver.recvfrom(8192)
        return received

    def __exit__(self, *_):
        self.sender.close()
        self.receiver.close()
