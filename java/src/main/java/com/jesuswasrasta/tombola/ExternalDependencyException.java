package com.jesuswasrasta.tombola;

public class ExternalDependencyException extends RuntimeException {

    private static final long serialVersionUID = -6564061367906106906L;

    public ExternalDependencyException() {
        super();
    }

    public ExternalDependencyException(String message, Throwable cause) {
        super(message, cause);
    }

    public ExternalDependencyException(String message) {
        super(message);
    }

    public ExternalDependencyException(Throwable cause) {
        super(cause);
    }

}

