import json
import csv
from datetime import datetime


class Reporting:

    @staticmethod
    def export_json(data, filename):

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as f:

            json.dump(
                data,
                f,
                indent=4
            )

    @staticmethod
    def export_csv(
        rows,
        filename
    ):

        if not rows:
            return

        with open(
            filename,
            "w",
            newline="",
            encoding="utf-8"
        ) as f:

            writer = csv.DictWriter(
                f,
                fieldnames=rows[0].keys()
            )

            writer.writeheader()

            writer.writerows(rows)

    @staticmethod
    def export_txt(
        text,
        filename
    ):

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as f:

            f.write(text)

    @staticmethod
    def timestamp():

        return datetime.now().strftime(
            "%Y%m%d_%H%M%S"
        )
