"""A noodle packet leaves its one-star verdict on the 2am ritual."""

from pathlib import Path

ENTRY = (
    "★☆☆☆☆ He ate me dry at 2:17am over the sink because the kettle "
    "was too much commitment; my expiry date is March, his bedtime "
    "expired in January."
)


def check_packet_verdict(line: str) -> None:
    """Guard the sink-side verdict: present, single-line, within the rim."""
    if not line.strip():
        raise ValueError("the packet has gone silent: entry is empty")
    if len(line) > 199:
        raise ValueError(f"review spills past 199 characters: {len(line)}")
    if "\n" in line:
        raise ValueError("one packet, one line: newline found")


def main() -> None:
    check_packet_verdict(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
