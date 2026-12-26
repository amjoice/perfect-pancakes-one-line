import os

LINE = (
    "Mix 120g flour:180ml buttermilk (2:3), 2 tsp baking powder, "
    "½ tsp soda, pinch salt, 1 yolk, 30g brown butter; rest 10 min, "
    "fold in stiff white, fry ¼-cup scoops med-low till bubbles pop; "
    "flip 45 sec."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
