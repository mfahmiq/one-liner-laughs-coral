"""One-Liner Laughs entry (u-coral-404-one-liner-laughs-aa872d41).

Writes the champion one-line joke byte-identically to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``) and prints it
to stdout. No network, no file reads, no secrets — the entry is a
fixed string, and the program's only job is to deliver it unchanged.
"""

ENTRY = "My smart fridge ordered milk on its own, then filed for custody of the leftovers."


def main() -> None:
    import os
    from pathlib import Path

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
