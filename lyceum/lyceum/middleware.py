from threading import Lock

from django.conf import settings


class ReverseMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.mutex = Lock()
        self.cnt = 0

    def __call__(self, request):
        response = self.get_response(request)
        if not settings.ALLOW_REVERSE:
            return response

        if "coffee" not in request.path:
            return response

        with self.mutex:
            self.cnt += 1
            if self.cnt % 10 == 0:
                original_content = response.content.decode().split()
                reversed_resp = []
                for word in original_content:
                    reversed_resp.append(word[::-1])

                response.content = " ".join(reversed_resp)

        return response
