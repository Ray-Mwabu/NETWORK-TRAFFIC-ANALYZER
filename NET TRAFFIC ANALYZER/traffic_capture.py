import threading
from collections import Counter
from scapy.all import sniff, IP

# Global counters
protocol_counter = Counter()
ip_counter = Counter()
_lock = threading.Lock()

def packet_callback(packet):
    """Callback for each captured packet."""
    global protocol_counter, ip_counter
    if IP in packet:
        ip_src = packet[IP].src
        proto = packet[IP].proto
        with _lock:
            protocol_counter[str(proto)] += 1
            ip_counter[ip_src] += 1

def capture_packets():
    """Capture packets indefinitely."""
    sniff(prn=packet_callback, store=False)

def start_capture():
    """Start packet capture in a separate thread."""
    t = threading.Thread(target=capture_packets, daemon=True)
    t.start()

def get_live_stats():
    """Return current protocol and IP stats."""
    with _lock:
        # Return copies to avoid threading issues
        return {
            'protocols': dict(protocol_counter),
            'top_ips': dict(ip_counter)
        }
