"""Two Hours Late, One Perfect Excuse — entry for make.fun.

A text to the boss after oversleeping two hours, at most 25 words.
Clause one names the victim and the missed thing with its time
(the boss's 9:00 review), then the true legible detail: Qiuqiu,
a 3.5 kg Bichon, slept on the 7:00 alarm. The last clause is the
panic image a flustered worker would really send: woke under her
at 9:00. No justification, no explanation after the turn.
"""
import os


def get_line():
    return (
        "Boss, missed your 9:00 review: Qiuqiu, 3.5 kg Bichon, "
        "slept on my 7:00 alarm. Woke under her at 9:00."
    )


def main():
    line = get_line()
    assert len(line.split()) <= 25, len(line.split())
    assert "9:00" in line and "7:00" in line
    assert 1 <= len(line) <= 180, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
