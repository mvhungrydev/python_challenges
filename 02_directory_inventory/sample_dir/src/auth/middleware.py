"""Auth middleware for request pipeline."""

EXCLUDED_PATHS = ["/health", "/metrics", "/ping"]

def requires_auth(handler):
    def wrapper(request):
        if request.get("path") in EXCLUDED_PATHS:
            return handler(request)
        token = request.get("headers", {}).get("Authorization")
        if not token:
            return {"status": 401, "body": "Unauthorized"}
        return handler(request)
    return wrapper
