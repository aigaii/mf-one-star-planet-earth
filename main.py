import os

REVIEW_LINE = (
    '1/5: Sold as "71% water" yet 97% of it dehydrates you to death, and the '
    "overhead heat lamp causes cancer if you stand outside twenty minutes."
)


def emit_review() -> None:
    assert 1 <= len(REVIEW_LINE) <= 159
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(REVIEW_LINE)


if __name__ == "__main__":
    emit_review()
