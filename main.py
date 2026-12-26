"""One-line pancake recipe entry (<=200 characters, one sentence)."""

LINE = (
    "Whisk 2 cups flour, 2 tsp baking powder, 1/2 tsp soda, 1 egg, 1 1/2 cups "
    "buttermilk just lumpy; rest 10 min, ladle on a medium buttered pan, "
    "flip once, never pressing, when bubbles pop and edges set."
)


def main() -> None:
    assert len(LINE) <= 200, len(LINE)
    assert LINE.count(".") == 1 and LINE.endswith(".")
    print(LINE)


if __name__ == "__main__":
    main()
