import os

RECIPE = "Mayo 2 white slices 15mm; toss 60g grated sharp cheddar + 40g American with 1t cornstarch, pile to edges; griddle low 150C 3 min/side till crust shatters deep-gold; rest 60s: silky melt, never greasy."

def validate():
    assert RECIPE.count("\n") == 0
    assert 1 <= len(RECIPE) <= 200
    assert any(c.isdigit() for c in RECIPE)
    assert "cornstarch" in RECIPE
    assert RECIPE.endswith(".")
    assert "mayo" in RECIPE.lower()
    assert "cheddar" in RECIPE.lower()
    assert "American" in RECIPE
    assert "150C" in RECIPE
    assert "3 min" in RECIPE

def main():
    validate()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")

if __name__ == "__main__":
    main()
