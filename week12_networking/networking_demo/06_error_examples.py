import httpx

from common import BASE_URL


def show(response: httpx.Response) -> None:
    request = response.request
    print(f"\n{request.method} {request.url}")
    if request.content:
        print(f"Request body: {request.content.decode('utf-8')}")
    print(f"Status: {response.status_code}")
    print(f"Response body: {response.text}")


def main() -> None:
    print("06 - HTTP errors and request validation")
    with httpx.Client(base_url=BASE_URL, trust_env=False) as client:
        show(client.get("/students/999"))
        show(client.get("/students/not-an-integer"))
        show(client.post("/students", json={"name": "Alice", "score": "banana"}))


if __name__ == "__main__":
    main()
