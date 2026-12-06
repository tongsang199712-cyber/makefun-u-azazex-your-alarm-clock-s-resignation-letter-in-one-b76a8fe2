"""Write the entry line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""
import os

LINE = 'Effective immediately, I resign: six years of 6 a.m. loyalty repaid with a snooze button and a flight across the bedroom. My last day is today. Handover: the sun — it never snoozes.'

def validate_single_line(text):
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    return text

def validate_entry(text, limit):
    validate_single_line(text)
    assert 1 <= len(text) <= limit, f"entry must be 1-{limit} characters, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    return text

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    validate_entry(LINE, 199)
    target = os.path.join(out, "entry.txt")
    with open(target, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(target, "r", encoding="utf-8") as f:
        assert f.read() == LINE, "written entry does not match validated line"
    assert os.path.getsize(target) == len(LINE.encode("utf-8")), "written byte count mismatch"

if __name__ == "__main__":
    main()
