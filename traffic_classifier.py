from pox.core import core
import pox.openflow.libopenflow_01 as of
from pox.lib.packet.ipv4 import ipv4
import time

log = core.getLogger()

class TrafficClassifier(object):
    def __init__(self, connection):
        self.connection = connection
        connection.addListeners(self)
        self.stats = {'TCP': 0, 'UDP': 0, 'ICMP': 0, 'Other': 0}
        self.last_log_time = time.time()

    def _handle_PacketIn(self, event):
        packet = event.parsed
        if not packet.parsed:
            return

        # 1. Classification Logic
        ip_packet = packet.find('ipv4')
        protocol_type = "Other"

        if ip_packet:
            if ip_packet.protocol == ipv4.TCP_PROTOCOL:
                protocol_type = 'TCP'
            elif ip_packet.protocol == ipv4.UDP_PROTOCOL:
                protocol_type = 'UDP'
            elif ip_packet.protocol == ipv4.ICMP_PROTOCOL:
                protocol_type = 'ICMP'
            
            # Update Stats
            self.stats[protocol_type] += 1
        else:
            # This handles ARP and other non-IP traffic
            self.stats['Other'] += 1

        if time.time() - self.last_log_time > 5:
            self.display_stats()
            self.last_log_time = time.time()

        # 2. THE FIX: Send Packet_Out to flood the current packet 
        # (This makes sure the first ping/ARP succeeds)
        msg = of.ofp_packet_out()
        msg.data = event.ofp
        msg.actions.append(of.ofp_action_output(port = of.OFPP_FLOOD))
        self.connection.send(msg)

        # 3. Install Flow Rule (Match-Action)
        flow_mod = of.ofp_flow_mod()
        flow_mod.match = of.ofp_match.from_packet(packet)
        flow_mod.idle_timeout = 20
        flow_mod.actions.append(of.ofp_action_output(port = of.OFPP_FLOOD))
        self.connection.send(flow_mod)

    def display_stats(self):
        total = sum(self.stats.values())
        log.info("--- Traffic Distribution ---")
        for proto, count in self.stats.items():
            percentage = (count / total * 100) if total > 0 else 0
            log.info(f"{proto}: {count} packets ({percentage:.2f}%)")

def launch():
    def start_switch(event):
        log.info("Controlling Switch %s" % (event.connection,))
        TrafficClassifier(event.connection)
    core.openflow.addListenerByName("ConnectionUp", start_switch)