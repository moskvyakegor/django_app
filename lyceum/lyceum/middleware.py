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
            original_content = response.content.decode(
                encoding="utf-8",
            ).split()
            reversed_resp = []
            for word in original_content:
                if not re.search(r"[а-яА-Я]", word):
                    reversed_resp.append(word)

                reversed_resp.append(word[::-1])

            response.content = " ".join(reversed_resp)

        return response
