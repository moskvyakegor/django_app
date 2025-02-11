from django.conf import settings


class ReverseMiddlware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.cnt = 1

    def __call__(self, request):
        response = self.get_response(request)
        if not settings.ALLOW_REVERSE:
            return response

        if "coffee" not in request.path:
            return response

        self.cnt += 1
        if self.cnt % 10 == 0:
            original_content = response.content.decode().split()
            reversed_resp = ""
            for word in original_content:
                reversed_resp += word[::-1] + " "

            response.content = reversed_resp.encode()

        return response
