"""Corgi astronaut slurping ramen in zero gravity — image entry."""

from pathlib import Path
import shutil

SOURCE = Path(__file__).resolve().parent / "entry.png"
DESTINATION = Path("/output/entry.png")


def emit_artwork() -> None:
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DESTINATION)


def main() -> None:
    emit_artwork()


if __name__ == "__main__":
    main()
