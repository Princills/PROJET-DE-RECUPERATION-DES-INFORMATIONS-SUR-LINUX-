import psutil


class ProcessInfo:

    @staticmethod
    def all_processes():

        data = []

        for proc in psutil.process_iter(
            [
                "pid",
                "name",
                "username",
                "cpu_percent",
                "memory_percent"
            ]
        ):

            try:

                data.append(
                    proc.info
                )

            except:
                pass

        return data

    @staticmethod
    def count():

        return len(
            psutil.pids()
        )
