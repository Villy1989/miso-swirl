from os import environ
from pathlib import Path

broth = (
    "Simmer 2 cups unsalted chicken stock with 1 tsp grated ginger for 5 min, "
    "boil 85 g instant ramen in it for 3 min, stir in 1 tbsp miso mashed with "
    "1 tsp butter off heat and top with sliced scallion."
)
assert len(broth) <= 200
bowl = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
bowl.write_bytes(broth.encode())
