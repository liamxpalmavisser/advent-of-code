# Advent of Code

A small Python workbench: one solution per day, automatic input fetching, example checks and timings.

## Setup

Install uv and just (macOS: `brew install uv just`), then run `uv sync` from this directory. Set the default year in `justfile` if needed.

For automatic input fetching, sign in at adventofcode.com and copy your session cookie into `~/.config/aocd/token` (create the directory first), or supply the `AOC_SESSION` environment variable. Treat the cookie as a password. Never commit it. Alternatively use `just local 3` and paste your input into `input.txt`.

## Daily workflow

```sh
just new 3
just test 3
just run 3
just watch 3
just fmt
```

An optional year follows the day, e.g. `just new 3 2025`. Scaffolding copies `template.py` into the day's `solution.py` and never overwrites existing files. `just new` downloads your personal input only if the file is absent. If you created an empty input offline, fill it manually or remove it before fetching.

## Examples

Paste the puzzle's examples and expected answers into `examples.json`. Multiple cases are supported; use `null` to skip a part that is not available yet.

```json
[
  {"input": "1\n2\n3", "part1": 6, "part2": null},
  {"input": "4\n5", "part1": 9, "part2": null}
]
```

Implement `part1(data)` and `part2(data)` in `solution.py`. Both receive raw text with trailing newlines removed. No framework imports are needed. Example failures exit nonzero; watch mode keeps running. Nothing is submitted automatically.

Keep puzzle inputs private. Avoid publishing copied puzzle text or examples; use a private repository if storing them.
