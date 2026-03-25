 from scapy.layers.inet import IP, TCP, ICMP
from logger import log_alert

def detect_packet(packet):
    if packet.haslayer(ICMP):
        msg = " ICMP (Ping) detected"
        print(msg)
        log_alert(msg)

    if packet.haslayer(TCP):
        if packet[TCP].dport == 80:
            msg = "🌐 HTTP Traffic detected"
            print(msg)
            log_alert(msg)

    if packet.haslayer(IP):
        src = packet[IP].src
        if src.startswith("192.168"):
            msg = f" Local IP detected: {src}"
            print(msg)
            log_alert(msg)