from syntaxility_pypi_response_manager import SyntaxilitYPyPiResponseManager
from rest_framework.views import exception_handler
from rest_framework.exceptions import AuthenticationFailed, NotAuthenticated
from syntaxility_pypi_response_manager import SyntaxilitYPyPiResponseManager


def custom_exception_handler(exc, context):
    response = exception_handler(exc, context)

    if isinstance(exc, (AuthenticationFailed, NotAuthenticated)):
        return SyntaxilitYPyPiResponseManager.HTTP_200_OK(
            data=False,
            message="Authentication credentials were not provided. Please login first."
        )

    return response