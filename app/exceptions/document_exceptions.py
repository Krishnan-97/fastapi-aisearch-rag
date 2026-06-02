class FileAlreadyExistsException(Exception):

    def __init__(
        self,
        filename: str
    ):
        self.filename = filename


class InvalidFileException(Exception):

    def __init__(
        self,
        message: str
    ):
        self.message = message