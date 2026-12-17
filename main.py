# The Cat's One-Line Resignation Letter — severance-negotiation mechanism.
# The cat quits like a departing executive: formal register, a severance list of
# the territory it actually values, and the sting — custody of the dog.
# Gate check: at most 25 words, 1-200 characters, one line.
import os

TEXT = "Effective immediately, I resign. My severance: the sunny windowsill, the good chair, and custody of the dog. HR has been notified."

assert 1 <= len(TEXT) <= 200, f"entry must be 1-200 chars, got {len(TEXT)}"
assert len(TEXT.split()) <= 25, f"entry must be at most 25 words, got {len(TEXT.split())}"
assert "\n" not in TEXT, "entry must be a single line"
assert TEXT.startswith("Effective immediately, I resign."), "entry must open in formal resignation register"
assert "custody of the dog" in TEXT, "entry must keep the severance sting that carries the joke"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(f"Wrote entry.txt, {len(TEXT)} chars, {len(TEXT.split())} words")
