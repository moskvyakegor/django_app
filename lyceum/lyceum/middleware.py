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
                charset = response.charset or "utf-8"
                content = response.content.decode(charset)

                words = re.split(r"(\s+|[,.@≈:)∑!?¡-])", content)
                processed_words = []

                for word in words:
                    if re.match(r"^[а-яА-ЯёЁ]+$", word):
                        processed_words.append(word[::-1])
                    else:
                        processed_words.append(word)

                new_content = "".join(processed_words)
                response.content = new_content.encode(charset)
            except UnicodeDecodeError:
                pass

        return response
