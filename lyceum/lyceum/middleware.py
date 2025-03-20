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
            if hasattr(response, "content") and response.content:
                try:
                    content_str = response.content.decode("utf-8")

                    original_content = content_str.split()
                    reversed_resp = []

                    for word in original_content:
                        if re.search(r"[а-яА-Я]", word):
                            reversed_resp.append(word[::-1])
                        else:
                            reversed_resp.append(word)

                    new_content = " ".join(reversed_resp).encode("utf-8")

                    response.content = new_content

                    if "Content-Length" in response:
                        response["Content-Length"] = str(len(new_content))
                except UnicodeDecodeError:
                    pass

        return response
