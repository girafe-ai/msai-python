import httpx

from common import BASE_URL, STUDENT_PATH


def show(response: httpx.Response) -> None:
    print(f"\n{response.request.method} {response.request.url}")
    print(f"Status: {response.status_code}")
    print(f"Content-Type: {response.headers.get('content-type')}")
    print(f"Parsed JSON: {response.json()}")


def main() -> None:
    print("05 - High-level HTTP client")
    with httpx.Client(base_url=BASE_URL, trust_env=False) as client:
        show(client.get("/students"))
        show(client.get(STUDENT_PATH))
        show(client.get("/students", params={"min_score": 10}))
        show(client.post("/students", json={"name": "Charlie", "score": 11}))
        show(client.get("/students", params={"min_score": 10}))


if __name__ == "__main__":
    main()
