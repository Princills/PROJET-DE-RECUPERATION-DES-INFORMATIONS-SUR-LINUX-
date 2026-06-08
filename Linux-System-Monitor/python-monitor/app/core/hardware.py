import psutil
import cpuinfo
import shutil
import os


class HardwareInfo:

    @staticmethod
    def cpu():

        info = cpuinfo.get_cpu_info()

        freq = psutil.cpu_freq()

        return {
            "brand": info.get("brand_raw"),
            "architecture": info.get("arch"),
            "cores": psutil.cpu_count(logical=False),
            "threads": psutil.cpu_count(logical=True),
            "current_freq":
                round(freq.current, 2) if freq else 0,
            "min_freq":
                round(freq.min, 2) if freq else 0,
            "max_freq":
                round(freq.max, 2) if freq else 0,
            "usage":
                psutil.cpu_percent(interval=1)
        }

    @staticmethod
    def memory():

        mem = psutil.virtual_memory()

        swap = psutil.swap_memory()

        return {
            "total":
                round(mem.total / 1024**3, 2),
            "used":
                round(mem.used / 1024**3, 2),
            "free":
                round(mem.available / 1024**3, 2),
            "percent":
                mem.percent,
            "swap_total":
                round(swap.total / 1024**3, 2),
            "swap_used":
                round(swap.used / 1024**3, 2)
        }

    @staticmethod
    def disks():

        result = []

        partitions = psutil.disk_partitions()

        for part in partitions:

            try:

                usage = psutil.disk_usage(
                    part.mountpoint
                )

                result.append({
                    "device": part.device,
                    "mountpoint":
                        part.mountpoint,
                    "filesystem":
                        part.fstype,
                    "total":
                        round(
                            usage.total /
                            1024**3, 2
                        ),
                    "used":
                        round(
                            usage.used /
                            1024**3, 2
                        ),
                    "free":
                        round(
                            usage.free /
                            1024**3, 2
                        ),
                    "percent":
                        usage.percent
                })

            except PermissionError:
                pass

        return result

    @staticmethod
    def battery():

        battery = psutil.sensors_battery()

        if battery:

            return {
                "percent":
                    battery.percent,
                "plugged":
                    battery.power_plugged,
                "time_left":
                    battery.secsleft
            }

        return None
