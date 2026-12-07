
import time
from functools import wraps


# Retry decorator
def retry(times, sleep_func=time.sleep):

    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):

            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)

                except Exception:
                    print("attempt", attempt, "failed")

                    if attempt == times:
                        raise

                    sleep_func(1)

        return wrapper

    return decorator


# Cache decorator
def ttl_cache(seconds, clock=time.time):

    def decorator(func):

        cache = {}

        @wraps(func)
        def wrapper(*args, **kwargs):

            key = (args, tuple(sorted(kwargs.items())))
            current_time = clock()

            if key in cache:
                result, saved_time = cache[key]

                if current_time - saved_time < seconds:
                    print("cache hit")
                    return result

            result = func(*args, **kwargs)

            cache[key] = (result, clock())

            return result

        return wrapper

    return decorator


# Count actual calls to the API
underlying_calls = 0


@ttl_cache(seconds=60)
@retry(times=3)
def get_rate(currency):

    global underlying_calls
    underlying_calls += 1

    if underlying_calls <= 2:
        raise Exception("API failed")

    return 83.2


# Test
print(get_rate('USD'))

print()

print(get_rate('USD'))

print()

print("underlying calls =", underlying_calls)
