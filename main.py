#!/usr/bin/env python3
"""One Perfect Dish: Nasi Goreng.

Writes a single concrete Indonesian recipe to /output/entry.txt.
Standard library only. No network, no randomness, no clock: the same
bytes come out on every run.
"""

import os

RECIPE = """NASI GORENG - smoky wok-fired fried rice, sweet-salty kecap manis, crowned with a crisp-edged egg.

Serves 2 - 20 minutes

INGREDIENTS
3 cups cold day-old jasmine rice; 2 eggs; 150 g chicken thigh, diced; 3 shallots, 3 garlic cloves, 2 red chillies, pounded to a paste; 1 tsp toasted shrimp paste (terasi); 2 tbsp kecap manis; 1 tbsp soy sauce; 1 tsp palm sugar; a pinch of salt and white pepper; 2 tbsp oil. To serve: krupuk, cucumber, tomato, spring onion.

METHOD
1. Heat the wok until it smokes; fry the eggs sunny-side up, edges crisp. Set aside.
2. Fry the paste and shrimp paste 2 minutes until fragrant and darkened.
3. Add the chicken; cook until browned. Tip in the rice, breaking every clump.
4. Splash in kecap manis, soy and palm sugar; toss hard 3 minutes until each grain glistens and smells of caramel and smoke.
5. Season, pile onto plates, top with the egg, krupuk and cucumber.

One plate, eaten hot, the yolk running into the rice.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
