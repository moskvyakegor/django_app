from django.conf import settings


class ReverseMiddleware:
    COUNT = 0

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if not settings.ALLOW_REVERSE:
            return response

        if "coffee" not in request.path:
            return response

        ReverseMiddleware.COUNT = (ReverseMiddleware.COUNT + 1) % 10
        if ReverseMiddleware.COUNT == 0:
            original_content = response.content.decode().split()
            reversed_resp = []
            for word in original_content:
                reversed_resp.append(word[::-1])

            response.content = " ".join(reversed_resp)

        return response
