import subprocess


class ServiceInfo:

    @staticmethod
    def services():

        try:

            output = subprocess.check_output(
                [
                    "systemctl",
                    "list-units",
                    "--type=service",
                    "--no-pager"
                ]
            ).decode()

            return output

        except Exception as e:

            return str(e)
