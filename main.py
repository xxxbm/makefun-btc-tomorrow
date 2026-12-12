"""BTC Tomorrow: the sharpest one-line call. Writes the line to /output/entry.txt."""
from pathlib import Path
LINE = "BTC closes tomorrow at $48,420: ETF inflows keep absorbing miner supply while short covering above $48,000 forces the squeeze."
MAX_CHARS = 160
def write_line(text):
    for target in (Path("/output/entry.txt"), Path("output/entry.txt")):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text + "\n", encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt anywhere")
def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} chars, limit is {MAX_CHARS}")
    write_line(LINE)
    print(LINE)
if __name__ == "__main__":
    main()
