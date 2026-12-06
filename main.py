"""One Perfect Dish entry — one concrete Indonesian recipe with amounts and steps."""
from os import environ
from pathlib import Path

# Cap is 1000 characters, counted on the str itself.

ENTRY = "Nasi Goreng Kampung: heat oil, fry 2 shallots, 3 garlic cloves and 2 red chillies until fragrant; push aside, scramble 1 egg; add 2 cups cold cooked rice, 1 tbsp kecap manis, 1 tsp soy sauce and salt; stir-fry 5 minutes on high heat; serve topped with a fried egg, cucumber slices and krupuk. Serves 2."

def entry_text():
    text = ENTRY.strip()
    if "\n" in text:
        raise ValueError("entry must be one line")
    if len(text) < 1 or len(text) > 1000:
        raise ValueError(f"entry length {len(text)} is outside 1..1000")
    return text

def run():
    out = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    body = entry_text()
    out.write_text(body + "\n", encoding="utf-8")
    print(f"entry.txt written: {len(body)} characters")

run()
