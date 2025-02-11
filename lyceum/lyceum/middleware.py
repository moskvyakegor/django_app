from django.conf import settings


class ReverseMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        if "coffee" not in request.path or not settings.ALLOW_REVERSE:
            return response

        count = request.session.get("coffee_cnt", 0) + 1
        request.session["coffee_cnt"] = count

        if count % 10 == 0:
            original_content = response.content.decode().split()
            reversed_resp = [word[::-1] for word in original_content]
            response.content = " ".join(reversed_resp)

        return response
