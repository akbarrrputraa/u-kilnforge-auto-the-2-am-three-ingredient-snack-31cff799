import os

ENTRY = """Crispy Cheesy Egg Ramen Pancake

Ingredients (exactly 3):
1. 1 pack instant ramen noodles, seasoning packet included
2. 1 egg
3. 1 slice cheese

Cook the noodles for 2 minutes and drain well. Whisk the egg with half the seasoning, toss in the noodles, then press them flat in a hot nonstick pan. Fry 2 minutes until the edges are lacy, crisp and golden. Lay the cheese on top, cover for 30 seconds until it melts into every strand, then fold in half. Salty, chewy and gooey in the middle, shatter-crisp at the edges: five minutes, one pan, straight back to bed happy.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
