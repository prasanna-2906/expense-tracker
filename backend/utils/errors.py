"""Domain errors raised by controllers; main.py maps them to HTTP responses."""


class NotFoundError(Exception):
    pass


class InvalidInputError(Exception):
    pass
