import sys

import requests

print(sys.version)
print(sys.executable)


def greet(who_to_greet: str) -> str:
    greeting = f"Hello, {who_to_greet}!"
    return greeting


r = requests.get("https://httpbin.org/get", timeout=10)
print(r.json())
