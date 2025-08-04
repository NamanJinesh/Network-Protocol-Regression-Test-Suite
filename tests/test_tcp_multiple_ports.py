from scapy.all import send
from utils.packet_utils import create_tcp_handshake_packets
from utils.logger import log_result

def test_tcp_multiple_ports():
    dst_ip = "192.168.1.10"
    open_ports = [22, 80, 443]
    for port in open_ports:
        syn, synack, ack = create_tcp_handshake_packets(dst_ip, port)
        send(syn, verbose=False)
        send(ack, verbose=False)
    result = {"test": "tcp_multiple_ports", "ports_tested": open_ports}
    log_result("tcp_multiple_ports", result)

test_tcp_multiple_ports()
