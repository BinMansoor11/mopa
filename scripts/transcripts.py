"""Get YouTube captions for a course, and compare lessons with them.

  python scripts/transcripts.py fetch transcripts/level-2/Pillars-of-Faith
  python scripts/transcripts.py check transcripts/level-2/Pillars-of-Faith level-2/Pillars-of-Faith.md
  python scripts/transcripts.py test

links.txt in the transcript folder has one lesson per line: 01 https://youtu.be/...
Needs: python -m pip install yt-dlp
"""
import difflib
import json
import re
import sys
import time
from pathlib import Path


def parse_captions(data):
    """YouTube json3 captions -> lines like '[01:05] text'."""
    lines = []
    for event in data["events"]:
        text = "".join(s.get("utf8", "") for s in event.get("segs", []))
        text = " ".join(text.split())
        if text:
            sec = event.get("tStartMs", 0) // 1000
            lines.append(f"[{sec // 60:02}:{sec % 60:02}] {text}")
    return lines


def pick_track(info):
    """Captions made by people first, then YouTube's automatic English ones."""
    manual = info.get("subtitles") or {}
    auto = info.get("automatic_captions") or {}
    options = [("manual", manual[k]) for k in sorted(manual) if k.split("-")[0] == "en"]
    options += [("automatic", auto[k]) for k in ("en-orig", "en") if k in auto]
    for kind, formats in options:
        for f in formats:
            if f.get("ext") == "json3":
                return kind, f["url"]
    raise ValueError("no English captions")


def fetch(folder):
    import yt_dlp

    failed = []
    with yt_dlp.YoutubeDL({"quiet": True, "no_warnings": True, "skip_download": True}) as ydl:
        for line in (folder / "links.txt").read_text(encoding="utf-8").splitlines():
            if not line.strip() or line.startswith("#"):
                continue
            number, url = line.split()[:2]
            out = folder / f"lesson-{int(number):02}.txt"
            if out.exists():
                print(out.name, "already saved, skipped")
                continue
            try:
                info = ydl.extract_info(url, download=False)
                kind, track = pick_track(info)
                lines = parse_captions(json.loads(ydl.urlopen(track).read()))
                if not lines:
                    raise ValueError("captions are empty")
            except Exception as e:  # keep going: one bad video must not stop the course
                print(out.name, "FAILED:", e)
                failed.append(number)
            else:
                head = [f"# {info['title']}", f"# {url}", f"# {kind} captions"]
                out.write_text("\n".join(head + lines) + "\n", encoding="utf-8")
                print(out.name, "saved |", info["title"], "|", kind)
            time.sleep(3)  # be gentle with YouTube
    if failed:
        sys.exit("Copy these lessons by hand: " + ", ".join(failed))


def words(text):
    return re.findall(r"\w+(?:'\w+)*", text.lower().replace("’", "'"))


def raw_words(text):
    lines = [x for x in text.splitlines() if not x.startswith("# ")]
    return words(" ".join(re.sub(r"^\[\d+:\d+\] ", "", x) for x in lines))


def lesson_words(text):
    return words(re.sub(r"(?m)^#.*$", "", text))  # our subheadings are not spoken words


def differences(raw, lesson):
    ops = difflib.SequenceMatcher(None, raw, lesson, autojunk=False).get_opcodes()
    return [
        f"...{' '.join(raw[max(0, a - 4):a])} [{' '.join(raw[a:b])}] -> [{' '.join(lesson[c:d])}]"
        for op, a, b, c, d in ops
        if op != "equal"
    ]


NUMBERS = """One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve Thirteen Fourteen
Fifteen Sixteen Seventeen Eighteen Nineteen Twenty""".split()


def split_lessons(text):
    """{1: text of Lesson One, 2: ...}"""
    parts = re.split(r"(?m)^# .*— Lesson (\w+)\s*$", text)
    return {NUMBERS.index(n) + 1: body for n, body in zip(parts[1::2], parts[2::2])}


def check(folder, course):
    raws = {int(p.stem[-2:]): p for p in folder.glob("lesson-*.txt")}
    lessons = split_lessons(course.read_text(encoding="utf-8"))
    for n in sorted(raws.keys() | lessons.keys()):
        if n not in raws or n not in lessons:
            print(f"\nLesson {n}: MISSING", "transcript" if n not in raws else "in course file")
            continue
        found = differences(raw_words(raws[n].read_text(encoding="utf-8")), lesson_words(lessons[n]))
        print(f"\nLesson {n}: {len(found)} differences (captions -> lesson)")
        print("\n".join("  " + x for x in found))


def test():
    data = {"events": [{"tStartMs": 65000, "segs": [{"utf8": "Taken"}, {"utf8": " jahada"}]},
                       {"tStartMs": 66000, "segs": [{"utf8": "\n"}]}, {"tStartMs": 67000}]}
    lines = parse_captions(data)
    assert lines == ["[01:05] Taken jahada"], lines
    raw = raw_words("# title\n" + "\n".join(lines))
    assert differences(raw, lesson_words("## Topic\n\n> Taken jahada.")) == []
    assert differences(raw, lesson_words("Taken Shahada.")) == ["...taken [jahada] -> [shahada]"]
    assert split_lessons("x\n# C — Lesson Two\nb\n# C — Lesson Ten\nj") == {2: "\nb\n", 10: "\nj"}
    print("ok")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    if args == ["test"]:
        test()
    elif len(args) == 2 and args[0] == "fetch":
        fetch(Path(args[1]))
    elif len(args) == 3 and args[0] == "check":
        check(Path(args[1]), Path(args[2]))
    else:
        sys.exit(__doc__)
