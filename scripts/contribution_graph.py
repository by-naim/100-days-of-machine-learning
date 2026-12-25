"""Render a repository-only 365-day Git activity graph (no external APIs)."""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import date, datetime, timedelta
from hashlib import sha256
from pathlib import Path
import re
import subprocess
from zoneinfo import ZoneInfo

DHAKA = ZoneInfo("Asia/Dhaka")
ROOT = Path(__file__).resolve().parents[1]
# Hash of the existing public Git author address; never render personal addresses.
AUTHOR_HASHES = {"61a726f8bd073117539d10fa37e4534988cd2b4aed9769811686e60e8dad7183"}
NOREPLY = re.compile(r"(?:214638213\+[a-z0-9-]+|by-naim)@users\.noreply\.github\.com")
# The previous organization commit was assistant-authored under the owner's identity.
EXCLUDED_SHAS = {"5cc86bbd2b0e1b34a3fe34ea9c1009f419b003e8"}
GENERATED_FILES = {
    "assets/contributions-light.svg",
    "assets/contributions-dark.svg",
}
PALETTES = {
    "light": ("#ffffff", "#24292f", "#57606a", "#d0d7de",
              ("#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39")),
    "dark": ("#0d1117", "#e6edf3", "#8b949e", "#30363d",
             ("#161b22", "#0e4429", "#006d32", "#26a641", "#39d353")),
}


def git(*args: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(ROOT), *args])


def owner_address(email: str) -> bool:
    email = email.strip().casefold()
    return sha256(email.encode()).hexdigest() in AUTHOR_HASHES or bool(NOREPLY.fullmatch(email))


def eligible(sha: str, email: str, name: str, committer: str, subject: str,
             changed_paths: set[str]) -> bool:
    if (sha in EXCLUDED_SHAS or not owner_address(email)
            or "[bot]" in name.casefold() or "[bot]" in committer.casefold()
            or subject.startswith(("chore(graph):", "chore(assistant):"))):
        return False
    return bool(changed_paths - GENERATED_FILES)


def collect(ref: str, end: date) -> Counter[date]:
    """Count non-merge, owner-attributed commits reachable from the selected ref."""
    start = end - timedelta(days=364)
    output = git("log", "--no-merges", "-z",
                 "--format=%H%x00%aI%x00%ae%x00%an%x00%cn%x00%s", ref, "--")
    fields = output.decode("utf-8", errors="replace").split("\0")
    if fields[-1] == "":
        fields.pop()
    if len(fields) % 6:
        raise ValueError("Unexpected git log record")
    counts: Counter[date] = Counter()
    for i in range(0, len(fields), 6):
        sha, timestamp, email, name, committer, subject = fields[i:i + 6]
        day = datetime.fromisoformat(timestamp).astimezone(DHAKA).date()
        if not start <= day <= end or not owner_address(email):
            continue
        changed = git("diff-tree", "--root", "--no-commit-id", "-r", "--name-only",
                      "-z", sha).decode("utf-8", errors="replace")
        if eligible(sha, email, name, committer, subject, set(changed.split("\0")) - {""}):
            counts[day] += 1
    return counts


def level(count: int) -> int:
    return 0 if count <= 0 else 1 if count == 1 else 2 if count <= 3 else 3 if count <= 5 else 4


def render(counts: Counter[date], end: date, theme: str) -> str:
    start = end - timedelta(days=364)
    offset = (start.weekday() + 1) % 7  # Sunday first
    dates = [start + timedelta(days=i) for i in range(365)]
    bg, fg, muted, border, colors = PALETTES[theme]
    total = sum(counts[d] for d in dates)
    active = sum(counts[d] > 0 for d in dates)
    width, height = 770, 190
    left, top, step, cell = 46, 62, 13, 10
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="heading description">',
        '<title id="heading">Repository contribution activity</title>',
        f'<desc id="description">{total} qualifying commits on {active} active days, {start} to {end}, Asia/Dhaka.</desc>',
        f'<rect x="0.5" y="0.5" width="{width-1}" height="{height-1}" rx="9" fill="{bg}" stroke="{border}"/>',
        f'<g font-family="Arial, sans-serif" font-size="10" fill="{muted}">',
        f'<text x="15" y="22" fill="{fg}" font-size="14" font-weight="bold">{total} commits · {active} active days</text>',
        f'<text x="15" y="37">{start} to {end} · Asia/Dhaka</text>',
    ]
    last_label = -100
    next_month = (start.replace(day=28) + timedelta(days=4)).replace(day=1)
    for i, day in enumerate(dates):
        week = (i + offset) // 7
        if ((i == 0 and (next_month - start).days >= 14) or day.day == 1) and week - last_label >= 3:
            parts.append(f'<text x="{left + week * step}" y="55">{day.strftime("%b")}</text>')
            last_label = week
        row = (i + offset) % 7
        x, y = left + week * step, top + row * step
        count = counts[day]
        label = f"{day.isoformat()}: {count} commit" + ("s" if count != 1 else "")
        parts.append(f'<rect data-date="{day}" x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{colors[level(count)]}"><title>{label}</title></rect>')
    for row, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        parts.append(f'<text x="13" y="{top + row * step + 8}">{name}</text>')
    parts.append('<text x="565" y="171">Less</text>')
    for i, color in enumerate(colors):
        parts.append(f'<rect x="{594 + i * 13}" y="162" width="10" height="10" rx="2" fill="{color}"/>')
    parts.append('<text x="665" y="171">More</text></g></svg>')
    return "\n".join(parts) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ref", default="HEAD", help="Commit history ref (default: HEAD)")
    parser.add_argument("--end", type=date.fromisoformat, default=datetime.now(DHAKA).date())
    args = parser.parse_args()
    counts = collect(args.ref, args.end)
    for theme in PALETTES:
        (ROOT / "assets" / f"contributions-{theme}.svg").write_text(render(counts, args.end, theme), encoding="utf-8")
    print(f"{sum(counts.values())} qualifying commits, {len(counts)} active days, 365 calendar days")


if __name__ == "__main__":
    main()
