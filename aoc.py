import argparse
import importlib.util
import json
from pathlib import Path
from time import perf_counter

from rich.console import Console
from rich.table import Table
from rich.text import Text

ROOT = Path(__file__).resolve().parent
console = Console()


def scaffold(folder, year, day, offline):
    folder.mkdir(parents=True, exist_ok=True)
    files = {
        "solution.py": (ROOT / "template.py").read_text(),
        "example.txt": "",
        "examples.json": json.dumps(
            [{"file": "example.txt", "part1": None, "part2": None}], indent=2
        )
        + "\n",
    }
    for name, content in files.items():
        path = folder / name
        if not path.exists():
            path.write_text(content)
    console.print(f"[green]✓[/] {folder.relative_to(ROOT)} ready")
    path = folder / "input.txt"
    if offline:
        path.touch(exist_ok=True)
    elif not path.exists() or path.stat().st_size == 0:
        from aocd import get_data

        path.write_text(get_data(year=year, day=day) + "\n")
        console.print("[green]✓[/] Puzzle input fetched")


def execute(folder, year, day, testing, selected_part=None):
    path = folder / "solution.py"
    spec = importlib.util.spec_from_file_location("solution", path)
    module = importlib.util.module_from_spec(spec)
    exec(compile(path.read_text(), str(path), "exec"), module.__dict__)
    cases = (
        json.loads((folder / "examples.json").read_text())
        if testing
        else [{"file": "input.txt"}]
    )
    table = Table(title=f"Advent of Code · {year} / {day:02}")
    for column in ("Case", "Part", "Status", "Answer", "Expected", "Time"):
        table.add_column(column)
    passed = failed = skipped = unchecked = 0
    for i, case in enumerate(cases, 1):
        data = (
            (folder / case["file"]).read_text() if "file" in case else case["input"]
        ).rstrip("\n")
        for part in ((selected_part,) if selected_part else (1, 2)):
            expected = case.get(f"part{part}")
            label = f"Example {i}" if testing else "Puzzle"
            start = perf_counter()
            try:
                answer = getattr(module, f"part{part}")(data)
                elapsed = perf_counter() - start
                if testing and expected is not None:
                    if answer is not None and str(answer) == str(expected):
                        status = "[green]✓ PASS[/]"
                        passed += 1
                    else:
                        status = "[red]✗ FAIL[/]"
                        failed += 1
                elif answer is None:
                    status = "[dim]– SKIP[/]"
                    skipped += 1
                elif testing:
                    status = "[yellow]○ UNCHECKED[/]"
                    unchecked += 1
                else:
                    status = "[cyan]● DONE[/]"
            except Exception as exc:
                elapsed = perf_counter() - start
                console.print_exception()
                answer = f"{type(exc).__name__}: {exc}"
                status = "[red]✗ ERROR[/]"
                failed += 1
            table.add_row(
                label,
                str(part),
                status,
                Text("" if answer is None else str(answer)),
                Text("–" if expected is None else str(expected)),
                f"{elapsed * 1000:.2f} ms",
            )
    console.print(table)
    if testing:
        console.print(
            f"{passed} passed · {failed} failed · "
            f"{unchecked} unchecked · {skipped} skipped"
        )
    return int(failed > 0)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["new", "test", "run", "watch"])
    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int, choices=range(1, 26), metavar="DAY")
    parser.add_argument("--offline", action="store_true")
    parser.add_argument("--part", type=int, choices=[1, 2])
    args = parser.parse_args()
    folder = ROOT / str(args.year) / f"day{args.day:02}"
    if args.command == "new":
        scaffold(folder, args.year, args.day, args.offline)
        return 0
    if args.command == "watch":
        from watchfiles import watch

        def check():
            try:
                execute(folder, args.year, args.day, True, args.part)
            except Exception:
                console.print_exception()

        check()
        for _ in watch(
            folder,
            watch_filter=lambda _, path: Path(path).suffix in {".py", ".json", ".txt"},
        ):
            check()
        return 0
    return execute(folder, args.year, args.day, args.command == "test", args.part)


if __name__ == "__main__":
    raise SystemExit(main())
