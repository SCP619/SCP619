#!/usr/bin/env python3
"""Render profile activity from GitHub's public contribution calendar."""

import argparse
import html
from html.parser import HTMLParser
import math
from pathlib import Path
import re
from urllib.request import Request, urlopen


USERNAME = "SCP619"
CALENDAR_URL = f"https://github.com/users/{USERNAME}/contributions"


class CalendarParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days = {}
        self.tooltips = {}
        self.tooltip_for = None
        self.tooltip_text = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "td" and "ContributionCalendar-day" in attrs.get("class", ""):
            date = attrs.get("data-date")
            if date:
                self.days[date] = (attrs.get("id"), int(attrs.get("data-level", "0")))
        elif tag == "tool-tip" and attrs.get("for", "").startswith("contribution-day-component-"):
            self.tooltip_for = attrs["for"]
            self.tooltip_text = []

    def handle_data(self, data):
        if self.tooltip_for:
            self.tooltip_text.append(data)

    def handle_endtag(self, tag):
        if tag == "tool-tip" and self.tooltip_for:
            text = "".join(self.tooltip_text).strip()
            match = re.match(r"(\d+|No) contributions? on ", text)
            if match:
                self.tooltips[self.tooltip_for] = 0 if match.group(1) == "No" else int(match.group(1))
            self.tooltip_for = None
            self.tooltip_text = []


def get_counts():
    request = Request(CALENDAR_URL, headers={"User-Agent": "SCP619-profile-activity/1.0"})
    with urlopen(request, timeout=30) as response:
        parser = CalendarParser()
        parser.feed(response.read().decode("utf-8"))
    if len(parser.days) < 300:
        raise RuntimeError(f"GitHub returned only {len(parser.days)} calendar days")
    counts = {}
    levels = {}
    for date, (cell_id, level) in parser.days.items():
        if cell_id not in parser.tooltips:
            raise RuntimeError(f"Missing contribution count for {date}")
        counts[date] = parser.tooltips[cell_id]
        levels[date] = level
    return counts, levels


def text(x, y, value, size=16, fill=None, weight=400, anchor=None, extra=""):
    attrs = [f'x="{x}"', f'y="{y}"', f'font-size="{size}"', f'font-weight="{weight}"']
    if fill:
        attrs.append(f'fill="{fill}"')
    if anchor:
        attrs.append(f'text-anchor="{anchor}"')
    if extra:
        attrs.append(extra)
    return f'<text {" ".join(attrs)}>{html.escape(str(value))}</text>'


def streaks(counts):
    dates = sorted(counts)
    longest = current = run = 0
    for date in dates:
        run = run + 1 if counts[date] else 0
        longest = max(longest, run)
    for date in reversed(dates):
        if counts[date]:
            current += 1
        elif current or date != dates[-1]:
            break
    return current, longest


def render(counts, levels, light=False):
    dates = sorted(counts)
    total = sum(counts.values())
    active = sum(value > 0 for value in counts.values())
    current, longest = streaks(counts)
    bg = "#ffffff" if light else "#030712"
    panel = "#f6f8fa" if light else "#060d18"
    primary = "#24292f" if light else "#e6edf3"
    muted = "#57606a" if light else "#94a3b8"
    grid = "#d8dee4" if light else "#223044"
    green = "#0d9488" if light else "#10b981"
    area = "#0d9488" if light else "#10b981"
    tiles = (["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"] if light else
             ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"])
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 835" width="1200" height="835" role="img" aria-labelledby="activity-title activity-desc">',
        f'<title id="activity-title">{USERNAME} GitHub activity</title>',
        f'<desc id="activity-desc">{total} contributions in the last year across {active} active days. Three charts show the same public and anonymized private contribution counts.</desc>',
        f'<rect width="1200" height="835" fill="{bg}"/>',
        f'<g font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Arial,sans-serif" fill="{primary}">',
    ]

    # Daily line graph, retaining the existing green-on-dark (or light) look.
    parts.append(f'<rect x="20" y="16" width="1160" height="350" rx="16" fill="{panel}"/>')
    parts.append(text(600, 51, "SHAKTIMAN CHOUDHURY's Contribution Graph", 25, muted, 700, "middle"))
    recent = dates[-31:]
    values = [counts[date] for date in recent]
    top = max(5, int(math.ceil(max(values) / 10) * 10))
    x0, x1, y0, y1 = 90, 1140, 100, 308
    for tick in range(6):
        value = top * tick / 5
        y = y1 - (y1 - y0) * tick / 5
        parts.append(f'<line x1="{x0}" x2="{x1}" y1="{y:.1f}" y2="{y:.1f}" stroke="{grid}" stroke-dasharray="3 4"/>')
        parts.append(text(77, f"{y + 5:.1f}", f"{value:g}", 13, muted, 600, "end"))
    xy = []
    for index, (date, value) in enumerate(zip(recent, values)):
        x = x0 + (x1 - x0) * index / (len(recent) - 1)
        y = y1 - (y1 - y0) * value / top
        xy.append((x, y))
        parts.append(text(f"{x:.1f}", 330, int(date[-2:]), 12, muted, 600, "middle"))
    line = " ".join(f"{x:.1f},{y:.1f}" for x, y in xy)
    fill_path = f'M {xy[0][0]:.1f} {y1} L ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in xy) + f' L {xy[-1][0]:.1f} {y1} Z'
    parts.append(f'<path d="{fill_path}" fill="{area}" fill-opacity="0.13"/>')
    parts.append(f'<polyline points="{line}" fill="none" stroke="{green}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>')
    for x, y in xy:
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.8" fill="{green}"/>')
    parts.append(text(600, 353, "Days", 14, muted, 600, "middle"))

    # GitHub-style calendar. The headline is generated from this same snapshot.
    parts.append(f'<rect x="20" y="388" width="1160" height="250" rx="16" fill="{panel}"/>')
    parts.append(text(48, 427, f"{total:,} contributions in the last year", 27, primary, 700))
    from datetime import date as Date, timedelta
    first = Date.fromisoformat(dates[0])
    first_sunday = first - timedelta(days=(first.weekday() + 1) % 7)
    xstart, ystart, step, cell = 78, 462, 19.8, 15
    month_labels = set()
    for date in dates:
        d = Date.fromisoformat(date)
        week = (d - first_sunday).days // 7
        day = (d.weekday() + 1) % 7
        x, y = xstart + week * step, ystart + day * 19
        level = levels[date]
        parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{cell}" height="{cell}" rx="3" fill="{tiles[level]}" stroke="{grid}" stroke-width="0.5"><title>{date}: {counts[date]} contributions</title></rect>')
        month_key = (d.year, d.month)
        if d.day <= 7 and month_key not in month_labels:
            parts.append(text(f"{x:.1f}", 455, d.strftime("%b"), 13, muted, 600))
            month_labels.add(month_key)
    for day, y in [("Mon", ystart + 19), ("Wed", ystart + 57), ("Fri", ystart + 95)]:
        parts.append(text(69, y + 12, day, 13, muted, 600, "end"))
    parts.append(text(957, 617, "Less", 13, muted, 600))
    for index, color in enumerate(tiles):
        parts.append(f'<rect x="1004" y="605" width="15" height="15" rx="3" fill="{color}"/>')
        parts[-1] = parts[-1].replace('x="1004"', f'x="{1004 + index * 21}"')
    parts.append(text(1114, 617, "More", 13, muted, 600))

    # One annual summary card, from the exact counts used above.
    parts.append(f'<rect x="240" y="661" width="720" height="154" rx="16" fill="{panel}" stroke="{grid}"/>')
    parts.append(text(600, 692, "GITHUB STATS", 16, muted, 700, "middle", 'letter-spacing="2"'))
    for x, value, label in [(370, f"{total:,}", "TOTAL CONTRIBUTIONS"), (600, current, "CURRENT STREAK"), (830, longest, "LONGEST STREAK")]:
        parts.append(text(x, 756, value, 43, green, 800, "middle"))
        parts.append(text(x, 784, label, 13, muted, 700, "middle", 'letter-spacing="1"'))
    parts.append('</g></svg>')
    return "".join(parts)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("assets/activity"))
    args = parser.parse_args()
    counts, levels = get_counts()
    args.output.mkdir(parents=True, exist_ok=True)
    for light, filename in [(False, "dark.svg"), (True, "light.svg")]:
        (args.output / filename).write_text(render(counts, levels, light), encoding="utf-8")
    print(f"Rendered {sum(counts.values())} contributions over {sum(v > 0 for v in counts.values())} active days")


if __name__ == "__main__":
    main()
