import re

from django.conf import settings


__all__ = ["ReverseMiddleware"]


class ReverseMiddleware:
    count = 0

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if not settings.ALLOW_REVERSE:
            return response

        ReverseMiddleware.count = (ReverseMiddleware.count + 1) % 10
        if ReverseMiddleware.count == 0:
            try:
                content = response.content.decode("utf-8")

                original_content = content.split()
                reversed_resp = []

                for word in original_content:
                    if re.search(r"[а-яА-Я]", word):
                        reversed_resp.append(word[::-1])
                    else:
                        reversed_resp.append(word)

                response.content = " ".join(reversed_resp).encode("utf-8")
            except UnicodeDecodeError:
                pass

        return response
