year := "2026"

[private]
default:
    @just --list

# Create a day and fetch input 
new day y=year:
    uv run aoc.py new {{y}} {{day}}

# Create a day without network access
local day y=year:
    uv run aoc.py new {{y}} {{day}} --offline

# Check examples
test day y=year:
    uv run aoc.py test {{y}} {{day}}

# Solve real input
run day y=year:
    uv run aoc.py run {{y}} {{day}}

# Rerun examples on changes
watch day y=year:
    uv run aoc.py watch {{y}} {{day}}

# Format and lint
fmt:
    uv run ruff check --fix .
    uv run ruff format .
