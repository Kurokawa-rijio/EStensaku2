"""ESの字数を数え、上限の9割〜10割に入っているかを確かめる。

数え方：改行は数えない。空白（半角・全角）は1字として数える。
使い方：python -m tools.charcount <上限> [file]（file を省くと標準入力）
"""

from __future__ import annotations

import argparse
import math
import sys
from dataclasses import dataclass
from pathlib import Path


@dataclass
class CheckResult:
    count: int
    limit: int
    minimum: int
    ok: bool
    too_long: bool
    too_short: bool


def count_chars(text: str) -> int:
    return len(text.replace("\r", "").replace("\n", ""))


def check(text: str, limit: int) -> CheckResult:
    n = count_chars(text)
    minimum = math.ceil(limit * 0.9)
    too_long = n > limit
    too_short = n < minimum
    return CheckResult(n, limit, minimum, not too_long and not too_short, too_long, too_short)


def message(r: CheckResult) -> str:
    if r.ok:
        return f"{r.count}/{r.limit}字 OK"
    label = "超過" if r.too_long else "不足"
    return f"{r.count}/{r.limit}字 {label}（目標{r.minimum}〜{r.limit}字）"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="ESの字数が上限の9割〜10割かを確かめる")
    ap.add_argument("limit", type=int)
    ap.add_argument("file", nargs="?")
    args = ap.parse_args(argv)
    text = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
    r = check(text, args.limit)
    print(message(r))
    return 0 if r.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
