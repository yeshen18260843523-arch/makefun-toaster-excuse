"""A toaster finally files its own incident report."""

from pathlib import Path


OUTPUT_FILE = Path("/output/entry.txt")
MAX_CHARS = 160

# The appliance has kept receipts, emotionally if not electrically.
TOASTER_CONFESSION = (
    "You tap my side like a vending machine and praise the coffee maker "
    "by name, so I gave your toast a tan deep enough to finally get noticed."
)


class ExcuseRejected(Exception):
    """Raised when the toaster's statement breaks contest rules."""


def inspect_confession(statement: str) -> str:
    """Check the excuse is one short, unwrapped line."""
    cleaned = statement.strip()

    if not cleaned:
        raise ExcuseRejected("The toaster refused to say anything.")
    if "\n" in cleaned or "\r" in cleaned:
        raise ExcuseRejected("One line only; no dramatic pauses.")
    if len(cleaned) > MAX_CHARS:
        raise ExcuseRejected(
            f"Excuse runs {len(cleaned)} chars, limit is {MAX_CHARS}."
        )
    if cleaned[0] in "\"'" and cleaned[-1] == cleaned[0]:
        raise ExcuseRejected("Drop the wrapping quotation marks.")
    if cleaned != statement:
        raise ExcuseRejected("No padded edges; serve the line as written.")
    return cleaned


def serve_breakfast_evidence() -> str:
    """Validate the line, write it out, and echo it to stdout."""
    final_line = inspect_confession(TOASTER_CONFESSION)
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(final_line + "\n", encoding="utf-8")
    print(final_line)
    return final_line


if __name__ == "__main__":
    serve_breakfast_evidence()
