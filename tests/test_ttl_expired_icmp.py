from scapy.all import send
from utils.packet_utils import create_ttl_expired_packet
from utils.logger import log_result

def test_ttl_expired_icmp():
    dst_ip = "8.8.8.8"
    pkt = create_ttl_expired_packet(dst_ip)
    send(pkt, verbose=False)
    result = {"test": "ttl_expired_icmp", "sent": True, "target": dst_ip}
    log_result("ttl_expired_icmp", result)

test_ttl_expired_icmp()
