import psutil


class UserInfo:

    @staticmethod
    def logged_users():

        users = []

        for user in psutil.users():

            users.append({
                "name": user.name,
                "terminal":
                    user.terminal,
                "host":
                    user.host,
                "started":
                    user.started
            })

        return users
