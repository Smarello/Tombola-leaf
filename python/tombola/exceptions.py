class ExternalDependencyException(RuntimeError):
    """
    Exception raised when external dependency operations are attempted during testing.
    This is a magic trick to simulate a non-testable dependency.
    """
    
    def __init__(self, message=None, cause=None):
        if message and cause:
            super().__init__(message)
            self.__cause__ = cause
        elif message:
            super().__init__(message)
        elif cause:
            super().__init__()
            self.__cause__ = cause
        else:
            super().__init__()
