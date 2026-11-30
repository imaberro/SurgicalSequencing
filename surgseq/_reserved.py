MESSAGE = ("This component is not part of the public showcase. The full implementation is "
           "available from the corresponding author on reasonable request (see README).")


def reserved(*_args, **_kwargs):
    raise NotImplementedError(MESSAGE)
