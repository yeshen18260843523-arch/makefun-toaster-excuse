"""Statement from a toaster with a long memory and a full crumb tray."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ToasterGrievance:
    neglected_part: str
    blamed_setting: int
    accusation: str

    def spoken_aloud(self) -> str:
        return (
            f"I burned it because you ignore my {self.neglected_part} for months, "
            f"then blame setting {self.blamed_setting} like I {self.accusation}."
        )


GRIEVANCE = ToasterGrievance(
    neglected_part="crumb tray",
    blamed_setting=4,
    accusation="invented arson",
)
CHARACTER_CEILING = 160


def inspect_excuse(excuse: str) -> str:
    if len(excuse) > CHARACTER_CEILING:
        raise ValueError("excuse overheated past 160 characters")
    if excuse.startswith(('"', "'")) or "\n" in excuse:
        raise ValueError("no quotation wrapper, no second line")
    if not excuse.startswith("I "):
        raise ValueError("the toaster speaks for itself, in first person")
    if "crumb tray" not in excuse or "setting 4" not in excuse:
        raise ValueError("the grudge needs its tray and its dial setting")
    return excuse


def pop_the_excuse() -> None:
    excuse = inspect_excuse(GRIEVANCE.spoken_aloud())
    try:
        tray = Path("/output")
        tray.mkdir(parents=True, exist_ok=True)
        (tray / "entry.txt").write_text(excuse, encoding="utf-8")
    except OSError:
        Path("./entry.txt").write_text(excuse, encoding="utf-8")
    print(excuse)


if __name__ == "__main__":
    pop_the_excuse()
