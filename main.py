"""Calm 3 A.M. outage status line, written to /output/entry.txt."""

STATUS = (
    "Production is down, coffee is up, and the one engineer who knows why "
    "is being woken with the good biscuits."
)


def publish(message: str) -> None:
    import os

    # One calm line, exact bytes.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as page:
        page.write(message.strip().encode("utf-8"))


if __name__ == "__main__":
    publish(STATUS)
