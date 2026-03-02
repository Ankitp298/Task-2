import time
from logs.models import RequestLog
import redis
from django.http import JsonResponse

redis_client = redis.StrictRedis(host='127.0.0.1', port=6379, db=0)


class LoggingMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()

        response = self.get_response(request)

        duration = time.time() - start_time

        ip = request.META.get("REMOTE_ADDR")
        endpoint = request.path
        status_code = response.status_code

        RequestLog.objects.create(
            ip_address=ip,
            endpoint=endpoint,
            status_code=status_code,
            response_time=duration
        )

        return response


class RateLimitMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):

        # Apply only to login & verify endpoints
        if request.path in ["/auth/login/", "/auth/verify-email/"]:

            ip = request.META.get("REMOTE_ADDR")

            block_key = f"block:{ip}"
            rate_key = f"rate:{ip}"
            violation_key = f"violation:{ip}"

            # 1️ Check if blocked
            if redis_client.exists(block_key):
                return JsonResponse(
                    {"error": "IP temporarily blocked"},
                    status=403
                )

            # 2️ Increment request counter
            request_count = redis_client.incr(rate_key)

            if request_count == 1:
                redis_client.expire(rate_key, 60)

            # 3️ Check limit
            if request_count > 5:

                violations = redis_client.incr(violation_key)

                if violations == 1:
                    redis_client.expire(violation_key, 600)

                # Block if 3 violations
                if violations >= 3:
                    redis_client.setex(block_key, 600, "blocked")

                return JsonResponse(
                    {"error": "Too many requests"},
                    status=429
                )

        return self.get_response(request)