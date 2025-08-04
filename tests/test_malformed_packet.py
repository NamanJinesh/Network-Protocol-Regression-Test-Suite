from scapy.all import IP, TCP, send
from utils.logger import log_result

def test_malformed_packet():
    pkt = IP(dst="192.168.1.10", ttl=1)/TCP(flags="S", chksum=0x1234)
    send(pkt, verbose=False)
    result = {"test": "malformed_packet", "status": "malformed TCP sent"}
    log_result("malformed_packet", result)

test_malformed_packet()
