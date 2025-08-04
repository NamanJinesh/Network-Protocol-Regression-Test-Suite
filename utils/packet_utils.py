from scapy.all import *

def create_tcp_handshake_packets(dst_ip, dst_port):
    ip = IP(dst=dst_ip)
    syn = ip/TCP(dport=dst_port, flags="S", seq=100)
    synack = ip/TCP(dport=dst_port, flags="SA", seq=200, ack=101)
    ack = ip/TCP(dport=dst_port, flags="A", seq=101, ack=201)
    return syn, synack, ack

def create_udp_stream(dst_ip, dst_port, count=20):
    return [IP(dst=dst_ip)/UDP(dport=dst_port)/Raw(load=f"Packet {i}") for i in range(count)]

def create_ttl_expired_packet(dst_ip):
    return IP(dst=dst_ip, ttl=1)/ICMP()
