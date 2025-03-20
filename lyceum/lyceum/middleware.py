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

                words = re.findall(r"\b\w+\b|[^\w\s]", content, re.UNICODE)
                reversed_words = []

                for word in words:
                    if re.search(r"[а-яА-Я]", word, re.UNICODE):
                        reversed_words.append(word[::-1])
                    else:
                        reversed_words.append(word)

                new_content = content
                index_counter = 0
                for i, word in enumerate(words):
                    start_index = new_content[index_counter:].find(word)
                    if start_index != -1:
                        start_index += index_counter
                        end_index = start_index + len(word)
                        new_content = (
                            new_content[:start_index]
                            + reversed_words[i]
                            + new_content[end_index:]
                        )
                        index_counter = end_index

                response.content = new_content.encode(charset)
            except UnicodeDecodeError:
                pass

        return response
