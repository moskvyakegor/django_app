import threading

from django.conf import settings


class ReverseMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.local = threading.local()

    def __call__(self, request):
        if not hasattr(self.local, "cnt"):
            self.local.cnt = 0

        response = self.get_response(request)
        if not settings.ALLOW_REVERSE:
            return response

        if "coffee" not in request.path:
            return response

        self.local.cnt += 1
        if self.local.cnt % 10 == 0:
            original_content = response.content.decode().split()
            reversed_resp = [word[::-1] for word in original_content]
            response.content = " ".join(reversed_resp)

        return response
