import os

ENTRY = """The Fake-Avocado Toast (9 minutes, 1 pan)
Serves 1. Protein: about 30g per serving.

Ingredients:
- 1 thick slice of bread
- 80g frozen peas
- 100g Greek yogurt
- 2 eggs
- 2 tsp oil
- 1/4 tsp chilli flakes
- 1/4 tsp garlic powder
- 1/4 tsp salt and 1/4 tsp black pepper

Steps:
1. Put peas in a dry pan on medium heat for 2 minutes, shaking once, until hot and bright green.
2. Tip peas into a mug with yogurt, garlic powder, half the salt and the pepper. Mash roughly with a fork; chunky is the point.
3. Wipe pan, add 1 tsp oil, toast bread about 1 minute per side until crisp and golden. Put on a plate.
4. Lower heat, add last 1 tsp oil. Beat eggs with rest of salt, pour in, stir slowly 2 minutes to soft, glossy curds. Off the heat while still slightly wet.
5. Spread pea smash thickly on toast, pile eggs on top, finish with chilli flakes. Eat at once: crunchy, creamy, tangy, warm.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
