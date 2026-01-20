from cow import Cow

class FileCow(Cow):
    def __init__(self, name, filename):
        self.name = name
        self.filename = filename

    def set_image(self, image):
        raise RuntimeError("Cannot reset FileCow Image")