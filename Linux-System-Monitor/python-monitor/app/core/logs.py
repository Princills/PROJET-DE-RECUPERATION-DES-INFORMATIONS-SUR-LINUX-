import subprocess


class LogInfo:

    @staticmethod
    def last_logs(lines=100):

        try:

            output = subprocess.check_output(
                [
                    "journalctl",
                    "-n",
                    str(lines),
                    "--no-pager"
                ]
            )

            return output.decode()

        except Exception as e:

            return str(e)
