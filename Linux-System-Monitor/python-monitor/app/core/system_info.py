import platform
import socket
import datetime
import psutil
import getpass


class SystemInfo:

    @staticmethod
    def get_info():

        uptime_seconds = (
            datetime.datetime.now().timestamp()
            - psutil.boot_time()
        )

        uptime = str(
            datetime.timedelta(
                seconds=int(uptime_seconds)
            )
        )

        return {
            "os": platform.system(),
            "release": platform.release(),
            "version": platform.version(),
            "kernel": platform.uname().release,
            "architecture": platform.machine(),
            "hostname": socket.gethostname(),
            "current_user": getpass.getuser(),
            "boot_time":
                datetime.datetime.fromtimestamp(
                    psutil.boot_time()
                ).strftime("%Y-%m-%d %H:%M:%S"),
            "uptime": uptime,
            "cpu_count": psutil.cpu_count(),
            "logical_cpu": psutil.cpu_count(logical=True)
        }
