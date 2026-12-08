# SkillForge Challenge Authoring & Verification Toolchain

This directory contains the single-source-of-truth toolchain used to verify SkillForge coding challenges across **Python**, **JavaScript**, and **C++**, and generate the JSON batch files loaded by the backend seed command.

## Prerequisites

The following CLI tools must be installed and available on `PATH` when running `build.py`:
- `python3` (Python 3.8+ runtime)
- `node` (Node.js)
- `g++` (GCC with C++17 support)

*(For local Windows development, you can run `build.py` inside the Docker backend container or CI `ubuntu-latest`, since generated JavaScript starters read `/dev/stdin`.)*

## Usage

Build and verify a batch spec (writes `backend/apps/problems/data/challenges/<batch>.json`):

```bash
python tools/problems/build.py tools/problems/specs/batch01.py
```

Verify without writing and fail if the committed JSON is out of date (used in CI):

```bash
python tools/problems/build.py tools/problems/specs/batch01.py --check
```

Run the unit tests for `build.py`:

```bash
pytest tools/problems/test_build.py
```

## Writing a Spec File

Each spec module in `tools/problems/specs/batchNN.py` defines:
- `BATCH = 'batchNN'`
- `PROBLEMS = [...]` — list of challenge dicts with:
  - `slug`, `title`, `chapter`, `stage`, `tier` (1–5), `order` (1–150), `difficulty`, `xp`, `tags`
  - `statement`, `in_fmt`, `out_fmt`, `constraints`, `explain`, `hint`, `samples` (default `2`)
  - `read`: starter-generation descriptors (see below), or provide `starters_override={'python': ..., 'javascript': ..., 'cpp': ...}` for custom input parsing
  - `tests`: list of raw stdin strings (first `samples` become visible sample examples)
  - `solutions`: `{'python': ..., 'javascript': ..., 'cpp': ...}`
  - `time_limits` *(optional)*: `{'python': 3.0, 'javascript': 3.0, 'cpp': 2.0}` copied into the output JSON
  - `brute` *(optional)*: Python source of a slow brute-force solution that **must exceed 10 seconds** on the largest test input

### Supported `read` Kinds for Starters
- `('int', 'n')` — single integer on one line
- `('ints', ['a', 'b'])` — multiple space-separated integers on one line
- `('line', 's')` — whole line of text
- `('intlist', ['n', 'nums'])` (or `'nums'`) — count `n` on line 1, `n` space-separated integers on line 2
- `('matrix', ['r', 'c', 'grid'])` (or `'grid'`) — `r c` on line 1, followed by `r` rows of `c` integers
- `('edges', ['n', 'm', 'edges'])` (or `'edges'`, or `['n', 'm', 'edges', True]` for weighted) — `n m` on line 1, followed by `m` edge lines
- `('words', 'words')` or `('words', ['n', 'words'])` — a line of space-separated words, or count `n` followed by `n` lines of words

## Output Normalization & Judge Parity

`build.py`'s `norm()` strips `\r`, trims trailing whitespace from each line, and drops trailing blank lines.
- **Judge0 (`backend/apps/submissions/engine/judge0.py`)**: sends `expected_output.strip()` and compares standard output ignoring trailing whitespace per line and trailing newlines.
- **DevFallbackEngine (`backend/apps/submissions/engine/dev_engine.py`)**: compares `stdout.strip() == expected_output.strip()`.

Using `norm()` matches Judge0's comparison and avoids false mismatches on trailing spaces/newlines.

## Runtime & Authoring Rules (Judge0 CE 1.13.x)

1. **Runtimes:**
   - **Python 3.8**: no `match`, no `X | Y` type unions, no `list[int]` runtime subscripts.
   - **Node.js 12**: no optional chaining `?.`, nullish coalescing `??`, `replaceAll()`, `.at()`, or `Object.hasOwn`.
   - **C++17 (GCC 9.2)**.
2. **Numeric & Recursion Limits:**
   - Keep all intermediate values below $2^{53}$ ($\approx 9 \times 10^{15}$) for exact JavaScript `Number` arithmetic.
   - Use moduli $\le 94{,}906{,}265$ when multiplying residues (e.g. `1000003` or `998244`).
   - Keep recursion depth $\le 900$.
3. **Performance & Size:**
   - Every test input must be under **250 KB**.
   - The Python reference solution must finish every test in **$\le 1.5$ seconds**.
   - Optional `brute` solutions must time out ($> 10$ seconds) on the largest test input.
   - All three reference solutions must produce **identical** normalized output on every test case.
