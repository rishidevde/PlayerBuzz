import urllib.request
import json

def test(url):
    try:
        print(f"Testing {url} ...")
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read().decode())
            print(f"  OK: {len(data)} items returned")
            if len(data) > 0:
                print(f"  Sample: {data[0]}")
    except Exception as e:
        print(f"  FAILED: {e}")

test("http://127.0.0.1:8081/api/players")
test("http://127.0.0.1:8081/api/feed")
test("http://127.0.0.1:8081/api/buzz/leaderboard")
