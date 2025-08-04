from scapy.all import send
from utils.packet_utils import create_udp_stream
from utils.logger import log_result
import time

def test_udp_burst():
    dst_ip = "192.168.1.10"
    dst_port = 5000
    packets = create_udp_stream(dst_ip, dst_port, count=25)
    sent_count = 0
    for pkt in packets:
        send(pkt, verbose=False)
        sent_count += 1
        time.sleep(0.05)  # simulate spacing between packets
    result = {"test": "udp_burst", "packets_sent": sent_count}
    log_result("udp_burst", result)

test_udp_burst()
