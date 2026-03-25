from scapy.all import sniff
from detector import detect_packet # type: ignore

def packet_callback(packet):
    detect_packet(packet)

print(" NIDS Started... Monitoring traffic...")
sniff(prn=packet_callback, store=0)