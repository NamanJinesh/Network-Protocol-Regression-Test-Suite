from scapy.all import send, sniff, TCP, IP
from utils.packet_utils import create_tcp_handshake_packets
from utils.logger import log_result
import time

def test_tcp_handshake():
    dst_ip = "192.168.1.10"
    dst_port = 80
    attempts = 3
    syn, synack, ack = create_tcp_handshake_packets(dst_ip, dst_port)

    sent_attempts = 0
    received_synack = False

    for i in range(attempts):
        print(f"Attempt {i+1}: Sending SYN")
        send(syn, verbose=False)
        sent_attempts += 1
        packets = sniff(timeout=3, filter=f"tcp and src host {dst_ip} and tcp[13] & 18 == 18")  # SYN-ACK filter
        if packets:
            print("Received SYN-ACK")
            received_synack = True
            break
        else:
            print("No SYN-ACK received, retrying...")

    if received_synack:
        print("Sending ACK to complete handshake")
        send(ack, verbose=False)

    result = {
        "test": "tcp_handshake_retries",
        "attempts": sent_attempts,
        "handshake_successful": received_synack
    }
    log_result("tcp_handshake_retries", result)

test_tcp_handshake()
