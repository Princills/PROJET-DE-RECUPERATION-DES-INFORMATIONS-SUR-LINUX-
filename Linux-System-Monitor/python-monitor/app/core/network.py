import psutil
import socket
import subprocess


class NetworkInfo:

    @staticmethod
    def interfaces():

        interfaces = []

        addrs = psutil.net_if_addrs()

        for interface, addr_list in addrs.items():

            interface_data = {
                "name": interface,
                "ipv4": "",
                "ipv6": "",
                "mac": ""
            }

            for addr in addr_list:

                if addr.family == socket.AF_INET:
                    interface_data["ipv4"] = addr.address

                elif addr.family == socket.AF_INET6:
                    interface_data["ipv6"] = addr.address

                else:
                    interface_data["mac"] = addr.address

            interfaces.append(interface_data)

        return interfaces

    @staticmethod
    def traffic():

        net = psutil.net_io_counters()

        return {
            "bytes_sent": net.bytes_sent,
            "bytes_recv": net.bytes_recv,
            "packets_sent": net.packets_sent,
            "packets_recv": net.packets_recv
        }

    @staticmethod
    def gateway():

        try:

            output = subprocess.check_output(
                "ip route",
                shell=True
            ).decode()

            for line in output.splitlines():

                if line.startswith("default"):
                    return line.split()[2]

        except:
            pass

        return "unknown"
