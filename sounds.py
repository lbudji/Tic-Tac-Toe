import sys

if sys.platform == "win32":
    import winsound

class Sounds:

    @staticmethod
    def click():
        if sys.platform == "win32":
            winsound.Beep(600, 100)

    @staticmethod
    def win():
        if sys.platform == "win32":
            winsound.Beep(1000, 300)

    @staticmethod
    def tie():
        if sys.platform == "win32":
            winsound.Beep(400, 400)
