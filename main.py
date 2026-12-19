"""Write the one reply that ends any group chat.

Fresh repo rebuild under ALDAY blanket permission:
the old candidate was gate-stopped, so this cold-
writes a new mechanism in this session instead of
parking. Receipt chain class: an external actor,
HR, already received the thread at an exact time,
and the consequence lands in the last two words.
"""

import os

LINE = "HR received this thread at 9:04. Please, keep typing."


def main() -> None:
    """Write the reply, at most 25 words and 280 characters."""
    assert len(LINE.split()) <= 25
    assert 1 <= len(LINE) <= 280 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
