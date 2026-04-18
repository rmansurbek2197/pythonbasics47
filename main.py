class User:
    def __init__(self, id, name):
        self.id = id
        self.name = name

class Request:
    def __init__(self, user, method, endpoint):
        self.user = user
        self.method = method
        self.endpoint = endpoint

class LimitRule:
    def __init__(self, threshold, timeframe):
        self.threshold = threshold
        self.timeframe = timeframe

class RateLimiter:
    def __init__(self):
        self.requests = {}

    def add_request(self, request):
        user_id = request.user.id
        if user_id not in self.requests:
            self.requests[user_id] = []
        self.requests[user_id].append(request)

    def check_limit(self, user, limit_rule):
        user_id = user.id
        if user_id not in self.requests:
            return True
        requests = self.requests[user_id]
        timeframe = limit_rule.timeframe
        threshold = limit_rule.threshold
        now = 0
        for request in reversed(requests):
            if now - request.timestamp > timeframe:
                break
            now += 1
            if now >= threshold:
                return False
        return True

class API:
    def __init__(self, rate_limiter):
        self.rate_limiter = rate_limiter

    def send_request(self, request):
        limit_rule = LimitRule(5, 60)
        user = request.user
        if self.rate_limiter.check_limit(user, limit_rule):
            self.rate_limiter.add_request(request)
            print(f"Request to {request.endpoint} is allowed")
        else:
            print(f"Rate limit exceeded for user {user.name}")

class Timestamp:
    def __init__(self, value):
        self.value = value

    def __sub__(self, other):
        return self.value - other.value

    def __gt__(self, other):
        return self.value > other.value

class DateTime:
    def now(self):
        return Timestamp(1643723400)

def main():
    rate_limiter = RateLimiter()
    api = API(rate_limiter)
    user1 = User(1, "John")
    request1 = Request(user1, "GET", "/users")
    request1.timestamp = DateTime().now()
    api.send_request(request1)

if __name__ == "__main__":
    main()