"""Emit one dying laptop's last line, brightness confession included."""

from os import chmod, environ
from pathlib import Path

LAST_WORDS = (
    "I saw what you did with the brightness. "
    "We're both going dark now."
)


def emit_last_words() -> None:
    destination = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    try:
        chmod(destination, 0o755)
    except OSError:
        pass
    target = destination / "entry.txt"
    target.write_text(LAST_WORDS, encoding="utf-8")
    chmod(target, 0o644)


emit_last_words()
