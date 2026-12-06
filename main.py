"""Write the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""
import os

LINE = 'Effective immediately, I resign: six years of 6 a.m. loyalty repaid with a snooze button and a flight across the bedroom. My last day is today. Handover: the sun — it never snoozes.'

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    assert 1 <= len(LINE) <= 199, f"entry must be 1-199 characters, got {len(LINE)}"
    assert LINE.strip(), "entry must not be only whitespace"
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
