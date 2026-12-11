"""Batch 04: Intermediate, tier 4 (chapters I6 to I10), 25 challenges."""
import random

BATCH = 'batch04'

JS_IN = "const lines = require('fs').readFileSync('/dev/stdin', 'utf8').split('\\n');\n"
CPP_H = (
    '#include <iostream>\n#include <string>\n#include <vector>\n'
    '#include <algorithm>\n#include <stack>\n#include <queue>\n'
    '#include <sstream>\n#include <unordered_map>\n'
    'using namespace std;\n\n'
)


def cpp(body):
    return (
        CPP_H
        + 'int main() {\n'
        + ''.join('    ' + l + '\n' for l in body.strip('\n').split('\n'))
        + '    return 0;\n}\n'
    )


def override_n_k_list(k_name='k', list_name='nums'):
    return {
        'python': (
            f'n, {k_name} = map(int, input().split())\n'
            f'{list_name} = list(map(int, input().split()))\n\n'
            '# Write your code below. Use print(...) to show your answer.\n'
        ),
        'javascript': (
            "const fs = require('fs');\n"
            "const lines = fs.readFileSync('/dev/stdin', 'utf8').split('\\n');\n"
            f"const [n, {k_name}] = lines[0].trim().split(/\\s+/).map(Number);\n"
            f"const {list_name} = (lines[1] || '').trim().split(/\\s+/).filter(Boolean).map(Number);\n\n"
            '// Write your code below. Use console.log(...) to show your answer.\n'
        ),
        'cpp': (
            '#include <iostream>\n#include <vector>\nusing namespace std;\n\n'
            'int main() {\n'
            f'    long long n, {k_name};\n'
            f'    cin >> n >> {k_name};\n'
            f'    vector<long long> {list_name}(n);\n'
            f'    for (long long i = 0; i < n; i++) cin >> {list_name}[i];\n\n'
            '    // Write your code below. Use cout << ... << endl; to show your answer.\n\n'
            '    return 0;\n}\n'
        ),
    }


def override_range_queries():
    return {
        'python': (
            'n, q = map(int, input().split())\n'
            'nums = list(map(int, input().split()))\n'
            'queries = [tuple(map(int, input().split())) for _ in range(q)]\n\n'
            '# Write your code below. Use print(...) to show your answer.\n'
        ),
        'javascript': (
            "const fs = require('fs');\n"
            "const lines = fs.readFileSync('/dev/stdin', 'utf8').split('\\n');\n"
            "const [n, q] = lines[0].trim().split(/\\s+/).map(Number);\n"
            "const nums = (lines[1] || '').trim().split(/\\s+/).filter(Boolean).map(Number);\n"
            'const queries = lines.slice(2, 2 + q).map(function(l) {\n'
            "  return l.trim().split(/\\s+/).map(Number);\n"
            '});\n\n'
            '// Write your code below. Use console.log(...) to show your answer.\n'
        ),
        'cpp': (
            '#include <iostream>\n#include <vector>\n#include <utility>\nusing namespace std;\n\n'
            'int main() {\n'
            '    long long n, q;\n'
            '    cin >> n >> q;\n'
            '    vector<long long> nums(n);\n'
            '    for (long long i = 0; i < n; i++) cin >> nums[i];\n'
            '    vector<pair<long long, long long>> queries(q);\n'
            '    for (long long i = 0; i < q; i++) cin >> queries[i].first >> queries[i].second;\n\n'
            '    // Write your code below. Use cout << ... << endl; to show your answer.\n\n'
            '    return 0;\n}\n'
        ),
    }


def override_lines_block(count_var, list_var, note='lines'):
    return {
        'python': (
            f'{count_var} = int(input())\n'
            f'{list_var} = [input().strip() for _ in range({count_var})]\n\n'
            '# Write your code below. Use print(...) to show your answer.\n'
        ),
        'javascript': (
            "const fs = require('fs');\n"
            "const lines = fs.readFileSync('/dev/stdin', 'utf8').split('\\n');\n"
            f'const {count_var} = parseInt(lines[0], 10);\n'
            f'const {list_var} = lines.slice(1, 1 + {count_var}).map(function(l) {{ return l.trim(); }});\n\n'
            '// Write your code below. Use console.log(...) to show your answer.\n'
        ),
        'cpp': (
            '#include <iostream>\n#include <string>\n#include <vector>\nusing namespace std;\n\n'
            'int main() {\n'
            f'    long long {count_var};\n'
            f'    cin >> {count_var};\n'
            f'    string _dummy;\n'
            f'    getline(cin, _dummy);\n'
            f'    vector<string> {list_var}({count_var});\n'
            f'    for (long long i = 0; i < {count_var}; i++) getline(cin, {list_var}[i]);\n\n'
            '    // Write your code below. Use cout << ... << endl; to show your answer.\n\n'
            '    return 0;\n}\n'
        ),
    }


def override_pair_lines(count_var='n', list_var='intervals'):
    return {
        'python': (
            f'{count_var} = int(input())\n'
            f'{list_var} = [tuple(map(int, input().split())) for _ in range({count_var})]\n\n'
            '# Write your code below. Use print(...) to show your answer.\n'
        ),
        'javascript': (
            "const fs = require('fs');\n"
            "const lines = fs.readFileSync('/dev/stdin', 'utf8').split('\\n');\n"
            f'const {count_var} = parseInt(lines[0], 10);\n'
            f'const {list_var} = lines.slice(1, 1 + {count_var}).map(function(l) {{\n'
            "  return l.trim().split(/\\s+/).map(Number);\n"
            '});\n\n'
            '// Write your code below. Use console.log(...) to show your answer.\n'
        ),
        'cpp': (
            '#include <iostream>\n#include <vector>\n#include <utility>\nusing namespace std;\n\n'
            'int main() {\n'
            f'    long long {count_var};\n'
            f'    cin >> {count_var};\n'
            f'    vector<pair<long long, long long>> {list_var}({count_var});\n'
            f'    for (long long i = 0; i < {count_var}; i++) cin >> {list_var}[i].first >> {list_var}[i].second;\n\n'
            '    // Write your code below. Use cout << ... << endl; to show your answer.\n\n'
            '    return 0;\n}\n'
        ),
    }


def override_gas_station():
    return {
        'python': (
            'n = int(input())\n'
            'gas = list(map(int, input().split()))\n'
            'cost = list(map(int, input().split()))\n\n'
            '# Write your code below. Use print(...) to show your answer.\n'
        ),
        'javascript': (
            "const fs = require('fs');\n"
            "const lines = fs.readFileSync('/dev/stdin', 'utf8').split('\\n');\n"
            'const n = parseInt(lines[0], 10);\n'
            "const gas = (lines[1] || '').trim().split(/\\s+/).filter(Boolean).map(Number);\n"
            "const cost = (lines[2] || '').trim().split(/\\s+/).filter(Boolean).map(Number);\n\n"
            '// Write your code below. Use console.log(...) to show your answer.\n'
        ),
        'cpp': (
            '#include <iostream>\n#include <vector>\nusing namespace std;\n\n'
            'int main() {\n'
            '    long long n;\n'
            '    cin >> n;\n'
            '    vector<long long> gas(n), cost(n);\n'
            '    for (long long i = 0; i < n; i++) cin >> gas[i];\n'
            '    for (long long i = 0; i < n; i++) cin >> cost[i];\n\n'
            '    // Write your code below. Use cout << ... << endl; to show your answer.\n\n'
            '    return 0;\n}\n'
        ),
    }


def P(
    slug,
    title,
    chapter,
    order,
    xp,
    tags,
    statement,
    in_fmt,
    out_fmt,
    constraints,
    read,
    tests,
    py,
    js,
    cp,
    explain='',
    hint='',
    samples=2,
    starters_override=None,
):
    item = dict(
        slug=slug,
        title=title,
        chapter=chapter,
        stage='intermediate',
        tier=4,
        order=order,
        difficulty='medium',
        xp=xp,
        tags=tags,
        statement=statement,
        in_fmt=in_fmt,
        out_fmt=out_fmt,
        constraints=constraints,
        read=read,
        tests=tests,
        explain=explain,
        hint=hint,
        samples=samples,
        solutions={'python': py, 'javascript': js, 'cpp': cpp(cp)},
    )
    if starters_override is not None:
        item['starters_override'] = starters_override
    return item


_rng = random.Random(202604)


def _rand_ints(n, lo=-1000, hi=1000):
    return [_rng.randint(lo, hi) for _ in range(n)]


def _fmt_mat(r, c, lo=-99, hi=99):
    rows = [' '.join(str(_rng.randint(lo, hi)) for _ in range(c)) for _ in range(r)]
    return f'{r} {c}\n' + '\n'.join(rows)


def _make_range_queries_large():
    n, q = 3000, 3000
    arr = _rand_ints(n, -10000, 10000)
    qs = []
    for _ in range(q):
        l = _rng.randint(1, n)
        r = _rng.randint(l, n)
        qs.append(f'{l} {r}')
    return f'{n} {q}\n' + ' '.join(str(x) for x in arr) + '\n' + '\n'.join(qs)


def _make_queue_large():
    ops = []
    for i in range(3000):
        r = _rng.random()
        if r < 0.45:
            ops.append(f'PUSH {_rng.randint(-1000, 1000)}')
        elif r < 0.7:
            ops.append('POP')
        elif r < 0.85:
            ops.append('FRONT')
        else:
            ops.append('SIZE')
    ops.append('SIZE')
    return f'{len(ops)}\n' + '\n'.join(ops)


def _make_activities_large():
    lines = ['4000']
    for _ in range(4000):
        s = _rng.randint(0, 10000)
        e = s + _rng.randint(1, 500)
        lines.append(f'{s} {e}')
    return '\n'.join(lines)


def _make_parens_large():
    st = []
    out = []
    pairs = {'(': ')', '[': ']', '{': '}'}
    opens = '([{'
    for _ in range(2500):
        if st and _rng.random() < 0.45:
            out.append(pairs[st.pop()])
        else:
            ch = _rng.choice(opens)
            st.append(ch)
            out.append(ch)
    while st:
        out.append(pairs[st.pop()])
    return ''.join(out)


def _make_gas_large():
    n = 3000
    cost = [_rng.randint(1, 50) for _ in range(n)]
    gas = list(cost)
    # Give station 1732 a slight surplus and station 1731 a deficit so start 1732 is unique
    gas[1731] = max(0, cost[1731] - 5)
    gas[1732] = cost[1732] + 6
    return f'{n}\n' + ' '.join(str(x) for x in gas) + '\n' + ' '.join(str(x) for x in cost)


_large_subarray = _rand_ints(4000, -10, 10)
_large_arr_4k = _rand_ints(4000, -100000, 100000)
_large_jump = [_rng.randint(1, 4) for _ in range(4000)]

PROBLEMS = [
# ---------------------------------------------------------------- I6: prefix-sums-and-grids (45 XP)
P('range-sum-queries', 'Range Sum Queries', 'i06-prefix-sums-and-grids', 76, 45, ['prefix-sum', 'arrays'],
  'Given `n` integers and `q` range queries `[l, r]` (1-based inclusive), compute the sum `nums[l - 1] + ... + nums[r - 1]` for each query in `O(1)` per query using prefix sums.',
  'Line 1: two integers `n` and `q`.\nLine 2: `n` space-separated integers.\nNext `q` lines: two 1-based integers `l` and `r`.',
  '`q` lines, each containing the sum for that query.',
  '1 <= n, q <= 5000\n-10^6 <= nums[i] <= 10^6\n1 <= l <= r <= n',
  [],
  [
      '5 3\n2 -1 4 7 -3\n1 3\n2 5\n4 4',
      '1 2\n42\n1 1\n1 1',
      '4 2\n0 0 0 0\n1 4\n2 3',
      '4 3\n-5 -2 -9 -1\n1 4\n2 3\n1 1',
      '6 3\n10 20 30 40 50 60\n1 6\n3 5\n5 6',
      _make_range_queries_large(),
  ],
  'import sys\ndata = list(map(int, sys.stdin.buffer.read().split()))\nn, q = data[0], data[1]\nnums = data[2:2 + n]\npref = [0] * (n + 1)\nfor i in range(n):\n    pref[i + 1] = pref[i] + nums[i]\nout = []\nidx = 2 + n\nfor _ in range(q):\n    l, r = data[idx], data[idx + 1]\n    idx += 2\n    out.append(str(pref[r] - pref[l - 1]))\nsys.stdout.write("\\n".join(out) + "\\n")\n',
  "const tokens = require('fs').readFileSync('/dev/stdin', 'utf8').trim().split(/\\s+/);\nlet p = 0;\nconst n = Number(tokens[p++]), q = Number(tokens[p++]);\nconst pref = new Array(n + 1);\npref[0] = 0;\nfor (let i = 0; i < n; i++) pref[i + 1] = pref[i] + Number(tokens[p++]);\nconst out = [];\nfor (let i = 0; i < q; i++) {\n  const l = Number(tokens[p++]), r = Number(tokens[p++]);\n  out.push(pref[r] - pref[l - 1]);\n}\nconsole.log(out.join('\\n'));\n",
  'long long n, q;\ncin >> n >> q;\nvector<long long> pref(n + 1, 0);\nfor (long long i = 0; i < n; i++) {\n    long long x;\n    cin >> x;\n    pref[i + 1] = pref[i] + x;\n}\nfor (long long i = 0; i < q; i++) {\n    long long l, r;\n    cin >> l >> r;\n    cout << (pref[r] - pref[l - 1]) << "\\n";\n}',
  explain='From index 1 to 3: 2 + (-1) + 4 = 5.',
  starters_override=override_range_queries()),

P('subarray-sum-equals-k', 'Subarray Sum Equals K', 'i06-prefix-sums-and-grids', 77, 45, ['prefix-sum', 'hashing', 'arrays'],
  'Given `n` integers (which may include zeros and negative values) and a target integer `k`, count how many non-empty contiguous subarrays have a sum equal to `k`.',
  'Line 1: two integers `n` and `k`.\nLine 2: `n` space-separated integers.',
  'One integer: the number of contiguous subarrays summing to `k`.',
  '1 <= n <= 10^4\n-10^6 <= nums[i], k <= 10^6',
  [],
  [
      '5 3\n1 2 3 -3 3',
      '4 0\n0 0 0 0',
      '1 5\n5',
      '1 5\n3',
      '6 -2\n1 -3 2 -2 0 -2',
      f'{len(_large_subarray)} 5\n' + ' '.join(str(x) for x in _large_subarray),
  ],
  'n, k = map(int, input().split())\nnums = list(map(int, input().split()))\ncnt = {0: 1}\npref = 0\nans = 0\nfor x in nums:\n    pref += x\n    ans += cnt.get(pref - k, 0)\n    cnt[pref] = cnt.get(pref, 0) + 1\nprint(ans)\n',
  JS_IN + "const [n, k] = lines[0].trim().split(/\\s+/).map(Number);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nconst cnt = new Map();\ncnt.set(0, 1);\nlet pref = 0, ans = 0;\nfor (let i = 0; i < n; i++) {\n  pref += nums[i];\n  ans += (cnt.get(pref - k) || 0);\n  cnt.set(pref, (cnt.get(pref) || 0) + 1);\n}\nconsole.log(ans);\n",
  'long long n, k;\ncin >> n >> k;\nunordered_map<long long, long long> cnt;\ncnt[0] = 1;\nlong long pref = 0, ans = 0;\nfor (long long i = 0; i < n; i++) {\n    long long x;\n    cin >> x;\n    pref += x;\n    auto it = cnt.find(pref - k);\n    if (it != cnt.end()) ans += it->second;\n    cnt[pref]++;\n}\ncout << ans << endl;',
  explain='Subarrays [1,2], [3], [3,-3,3], and [3] at index 4 all sum to 3 -> 4 subarrays.',
  starters_override=override_n_k_list('k', 'nums')),

P('matrix-transpose', 'Matrix Transpose', 'i06-prefix-sums-and-grids', 78, 45, ['matrices', 'arrays'],
  'Given an `r x c` grid of integers, print its **transpose** — the `c x r` matrix formed by turning every row `i` into column `i`.',
  'Line 1: two integers `r` and `c`.\nNext `r` lines: `c` space-separated integers.',
  '`c` lines, each containing `r` space-separated integers.',
  '1 <= r, c <= 100\n-10^6 <= grid[i][j] <= 10^6',
  [('matrix', ['r', 'c', 'grid'])],
  [
      '2 3\n1 2 3\n4 5 6',
      '1 1\n-7',
      '1 4\n5 -2 8 0',
      '4 1\n9\n8\n7\n6',
      '3 3\n1 2 3\n4 5 6\n7 8 9',
      _fmt_mat(45, 55),
  ],
  'r, c = map(int, input().split())\ngrid = [list(map(int, input().split())) for _ in range(r)]\nfor j in range(c):\n    print(" ".join(str(grid[i][j]) for i in range(r)))\n',
  JS_IN + "const [r, c] = lines[0].trim().split(/\\s+/).map(Number);\nconst grid = lines.slice(1, 1 + r).map(function(l) { return l.trim().split(/\\s+/).map(Number); });\nconst out = [];\nfor (let j = 0; j < c; j++) {\n  const row = [];\n  for (let i = 0; i < r; i++) row.push(grid[i][j]);\n  out.push(row.join(' '));\n}\nconsole.log(out.join('\\n'));\n",
  'long long r, c;\ncin >> r >> c;\nvector<vector<long long>> grid(r, vector<long long>(c));\nfor (long long i = 0; i < r; i++)\n    for (long long j = 0; j < c; j++) cin >> grid[i][j];\nfor (long long j = 0; j < c; j++) {\n    for (long long i = 0; i < r; i++) {\n        if (i > 0) cout << " ";\n        cout << grid[i][j];\n    }\n    cout << "\\n";\n}',
  explain='Rows [1,2,3] and [4,5,6] become columns: 1 4 / 2 5 / 3 6.'),

P('spiral-order', 'Spiral Order', 'i06-prefix-sums-and-grids', 79, 45, ['matrices', 'simulation'],
  'Given an `r x c` matrix, print all `r * c` elements in **clockwise spiral order**, starting from the top-left corner and moving right, then down, then left, then up.',
  'Line 1: two integers `r` and `c`.\nNext `r` lines: `c` space-separated integers.',
  'One line containing all elements in spiral order, separated by spaces.',
  '1 <= r, c <= 100\n-10^6 <= grid[i][j] <= 10^6',
  [('matrix', ['r', 'c', 'grid'])],
  [
      '3 3\n1 2 3\n4 5 6\n7 8 9',
      '1 4\n10 20 30 40',
      '4 1\n1\n2\n3\n4',
      '1 1\n99',
      '3 4\n1 2 3 4\n5 6 7 8\n9 10 11 12',
      _fmt_mat(40, 40),
  ],
  'r, c = map(int, input().split())\ngrid = [list(map(int, input().split())) for _ in range(r)]\ntop, bot, left, right = 0, r - 1, 0, c - 1\nans = []\nwhile top <= bot and left <= right:\n    for j in range(left, right + 1):\n        ans.append(grid[top][j])\n    top += 1\n    for i in range(top, bot + 1):\n        ans.append(grid[i][right])\n    right -= 1\n    if top <= bot:\n        for j in range(right, left - 1, -1):\n            ans.append(grid[bot][j])\n        bot -= 1\n    if left <= right:\n        for i in range(bot, top - 1, -1):\n            ans.append(grid[i][left])\n        left += 1\nprint(*ans)\n',
  JS_IN + "const [r, c] = lines[0].trim().split(/\\s+/).map(Number);\nconst grid = lines.slice(1, 1 + r).map(function(l) { return l.trim().split(/\\s+/).map(Number); });\nlet top = 0, bot = r - 1, left = 0, right = c - 1;\nconst ans = [];\nwhile (top <= bot && left <= right) {\n  for (let j = left; j <= right; j++) ans.push(grid[top][j]);\n  top++;\n  for (let i = top; i <= bot; i++) ans.push(grid[i][right]);\n  right--;\n  if (top <= bot) {\n    for (let j = right; j >= left; j--) ans.push(grid[bot][j]);\n    bot--;\n  }\n  if (left <= right) {\n    for (let i = bot; i >= top; i--) ans.push(grid[i][left]);\n    left++;\n  }\n}\nconsole.log(ans.join(' '));\n",
  'long long r, c;\ncin >> r >> c;\nvector<vector<long long>> grid(r, vector<long long>(c));\nfor (long long i = 0; i < r; i++)\n    for (long long j = 0; j < c; j++) cin >> grid[i][j];\nlong long top = 0, bot = r - 1, left = 0, right = c - 1;\nvector<long long> ans;\nwhile (top <= bot && left <= right) {\n    for (long long j = left; j <= right; j++) ans.push_back(grid[top][j]);\n    top++;\n    for (long long i = top; i <= bot; i++) ans.push_back(grid[i][right]);\n    right--;\n    if (top <= bot) {\n        for (long long j = right; j >= left; j--) ans.push_back(grid[bot][j]);\n        bot--;\n    }\n    if (left <= right) {\n        for (long long i = bot; i >= top; i--) ans.push_back(grid[i][left]);\n        left++;\n    }\n}\nfor (size_t k = 0; k < ans.size(); k++) {\n    if (k > 0) cout << " ";\n    cout << ans[k];\n}\ncout << endl;',
  explain='Top row 1 2 3, right col 6 9, bottom 8 7, left 4, center 5.'),

P('rotate-a-matrix', 'Rotate a Matrix', 'i06-prefix-sums-and-grids', 80, 45, ['matrices', 'arrays'],
  'Given an `n x n` square matrix (provided with dimensions `r c` where `r = c = n`), rotate it **90 degrees clockwise** and print the resulting matrix.',
  'Line 1: two equal integers `r` and `c` (`r = c = n`).\nNext `r` lines: `c` space-separated integers.',
  '`n` lines of `n` space-separated integers forming the rotated matrix.',
  '1 <= r = c <= 100\n-10^6 <= grid[i][j] <= 10^6',
  [('matrix', ['r', 'c', 'grid'])],
  [
      '3 3\n1 2 3\n4 5 6\n7 8 9',
      '2 2\n1 2\n3 4',
      '1 1\n-5',
      '4 4\n1 2 3 4\n5 6 7 8\n9 10 11 12\n13 14 15 16',
      '3 3\n-1 0 1\n-2 0 2\n-3 0 3',
      _fmt_mat(45, 45),
  ],
  'r, c = map(int, input().split())\ngrid = [list(map(int, input().split())) for _ in range(r)]\nfor j in range(c):\n    print(" ".join(str(grid[r - 1 - i][j]) for i in range(r)))\n',
  JS_IN + "const [r, c] = lines[0].trim().split(/\\s+/).map(Number);\nconst grid = lines.slice(1, 1 + r).map(function(l) { return l.trim().split(/\\s+/).map(Number); });\nconst out = [];\nfor (let j = 0; j < c; j++) {\n  const row = [];\n  for (let i = r - 1; i >= 0; i--) row.push(grid[i][j]);\n  out.push(row.join(' '));\n}\nconsole.log(out.join('\\n'));\n",
  'long long r, c;\ncin >> r >> c;\nvector<vector<long long>> grid(r, vector<long long>(c));\nfor (long long i = 0; i < r; i++)\n    for (long long j = 0; j < c; j++) cin >> grid[i][j];\nfor (long long j = 0; j < c; j++) {\n    for (long long i = r - 1; i >= 0; i--) {\n        if (i < r - 1) cout << " ";\n        cout << grid[i][j];\n    }\n    cout << "\\n";\n}',
  explain='Rotating [[1,2,3],[4,5,6],[7,8,9]] clockwise puts column 0 in reverse (7 4 1) as the first row.'),

# ---------------------------------------------------------------- I7: recursion (50 XP)
P('digit-sum-recursive', 'Digit Sum (Recursive)', 'i07-recursion', 81, 50, ['recursion', 'math'],
  'Write a **recursive** function to compute the sum of all decimal digits of a non-negative integer `n`.',
  'One integer `n`.',
  'One integer: the sum of the digits of `n`.',
  '0 <= n <= 10^15',
  [('int', 'n')],
  ['4729', '0', '9', '1000000000000000', '999999999999999', '123456789012345'],
  'def digit_sum(n):\n    if n < 10:\n        return n\n    return (n % 10) + digit_sum(n // 10)\n\nn = int(input())\nprint(digit_sum(n))\n',
  JS_IN + "function digitSum(n) {\n  if (n < 10) return n;\n  return (n % 10) + digitSum(Math.floor(n / 10));\n}\nconst n = parseInt(lines[0], 10);\nconsole.log(digitSum(n));\n",
  'long long digitSum(long long n) {\n    if (n < 10) return n;\n    return (n % 10) + digitSum(n / 10);\n}\n\nint main() {\n    long long n;\n    cin >> n;\n    cout << digitSum(n) << endl;\n    return 0;\n}\n' if False else 'long long n;\ncin >> n;\nauto ds = [&](auto& self, long long x) -> long long {\n    if (x < 10) return x;\n    return (x % 10) + self(self, x / 10);\n};\ncout << ds(ds, n) << endl;',
  explain='4 + 7 + 2 + 9 = 22.'),

P('fibonacci-memoization', 'Fibonacci with Memoization', 'i07-recursion', 82, 50, ['recursion', 'memoization', 'math'],
  'Recall `F(0) = 0`, `F(1) = 1`, and `F(n) = F(n - 1) + F(n - 2)`. Use **recursion with memoization** to compute `F(n) mod 1000003` for `n` up to `800`.',
  'One integer `n`.',
  'One integer: `F(n) % 1000003`.',
  '0 <= n <= 800',
  [('int', 'n')],
  ['10', '0', '1', '35', '250', '800'],
  'MOD = 1000003\nmemo = {0: 0, 1: 1}\n\ndef fib(n):\n    if n not in memo:\n        memo[n] = (fib(n - 1) + fib(n - 2)) % MOD\n    return memo[n]\n\nprint(fib(int(input())))\n',
  JS_IN + "const MOD = 1000003;\nconst memo = {0: 0, 1: 1};\nfunction fib(n) {\n  if (memo[n] === undefined) memo[n] = (fib(n - 1) + fib(n - 2)) % MOD;\n  return memo[n];\n}\nconsole.log(fib(parseInt(lines[0], 10)));\n",
  'const long long MOD = 1000003;\nlong long n;\ncin >> n;\nvector<long long> memo(n + 2, -1);\nmemo[0] = 0;\nmemo[1] = 1;\nauto fib = [&](auto& self, long long x) -> long long {\n    if (memo[x] == -1) memo[x] = (self(self, x - 1) + self(self, x - 2)) % MOD;\n    return memo[x];\n};\ncout << fib(fib, n) << endl;',
  explain='F(10) = 55, and 55 % 1000003 = 55.'),

P('fast-power', 'Fast Power', 'i07-recursion', 83, 50, ['recursion', 'math'],
  'Compute `a^n mod 1000003` using divide-and-conquer (binary exponentiation): split `a^n` into `(a^(n//2))^2` (multiplying by `a` if `n` is odd). Assume `0^0 = 1`.',
  'One line with two integers `a` and `n`.',
  'One integer: `(a^n) % 1000003`.',
  '0 <= a <= 10^6\n0 <= n <= 10^9',
  [('ints', ['a', 'n'])],
  ['2 10', '0 0', '5 0', '0 9', '123456 987654321', '999999 1000000000'],
  'MOD = 1000003\n\ndef power(a, n):\n    if n == 0:\n        return 1\n    half = power(a, n // 2)\n    sq = (half * half) % MOD\n    return (sq * a) % MOD if n % 2 else sq\n\na, n = map(int, input().split())\nprint(power(a % MOD, n))\n',
  JS_IN + "const MOD = 1000003;\nfunction power(a, n) {\n  if (n === 0) return 1;\n  const half = power(a, Math.floor(n / 2));\n  const sq = (half * half) % MOD;\n  return n % 2 === 1 ? (sq * a) % MOD : sq;\n}\nconst [a, n] = lines[0].trim().split(/\\s+/).map(Number);\nconsole.log(power(a % MOD, n));\n",
  'const long long MOD = 1000003;\nlong long a, n;\ncin >> a >> n;\nauto power = [&](auto& self, long long base, long long exp) -> long long {\n    if (exp == 0) return 1;\n    long long half = self(self, base, exp / 2);\n    long long sq = (half * half) % MOD;\n    return (exp % 2 == 1) ? (sq * base) % MOD : sq;\n};\ncout << power(power, a % MOD, n) << endl;',
  explain='2^10 = 1024.'),

P('binary-strings-of-length-n', 'Binary Strings of Length N', 'i07-recursion', 84, 50, ['recursion', 'strings'],
  'Given an integer `n`, recursively generate and print **all binary strings of length `n`** (composed of `0` and `1`) in **lexicographical order**, one per line.',
  'One integer `n`.',
  '`2^n` lines in lexicographical order (`0` before `1`).',
  '1 <= n <= 10',
  [('int', 'n')],
  ['2', '1', '3', '4', '5', '10'],
  'n = int(input())\nout = []\ndef gen(cur):\n    if len(cur) == n:\n        out.append(cur)\n        return\n    gen(cur + "0")\n    gen(cur + "1")\ngen("")\nprint("\\n".join(out))\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst out = [];\nfunction gen(cur) {\n  if (cur.length === n) { out.push(cur); return; }\n  gen(cur + '0');\n  gen(cur + '1');\n}\ngen('');\nconsole.log(out.join('\\n'));\n",
  'long long n;\ncin >> n;\nvector<string> out;\nstring cur;\nauto gen = [&](auto& self) -> void {\n    if ((long long)cur.size() == n) { out.push_back(cur); return; }\n    cur.push_back(\'0\');\n    self(self);\n    cur.back() = \'1\';\n    self(self);\n    cur.pop_back();\n};\ngen(gen);\nfor (const string& s : out) cout << s << "\\n";',
  explain='For n=2: 00, 01, 10, 11.'),

P('tower-of-hanoi', 'Tower of Hanoi', 'i07-recursion', 85, 50, ['recursion'],
  'You have `n` disks stacked from smallest (top) to largest (bottom) on peg `A`, and two empty pegs `B` (auxiliary) and `C` (destination).\n\nMove all `n` disks from `A` to `C` without ever placing a larger disk on top of a smaller one. Print the minimum number of moves on line 1, followed by each move as `<from> -> <to>`.',
  'One integer `n`.',
  'Line 1: minimum total moves (`2^n - 1`).\nNext `2^n - 1` lines: moves in order as `A -> C`, etc.',
  '1 <= n <= 11',
  [('int', 'n')],
  ['2', '1', '3', '4', '6', '11'],
  'n = int(input())\nmoves = []\ndef hanoi(k, src, dst, aux):\n    if k == 0:\n        return\n    hanoi(k - 1, src, aux, dst)\n    moves.append(f"{src} -> {dst}")\n    hanoi(k - 1, aux, dst, src)\nhanoi(n, "A", "C", "B")\nprint(len(moves))\nprint("\\n".join(moves))\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst moves = [];\nfunction hanoi(k, src, dst, aux) {\n  if (k === 0) return;\n  hanoi(k - 1, src, aux, dst);\n  moves.push(src + ' -> ' + dst);\n  hanoi(k - 1, aux, dst, src);\n}\nhanoi(n, 'A', 'C', 'B');\nconsole.log(moves.length);\nconsole.log(moves.join('\\n'));\n",
  'long long n;\ncin >> n;\nvector<string> moves;\nauto hanoi = [&](auto& self, long long k, char src, char dst, char aux) -> void {\n    if (k == 0) return;\n    self(self, k - 1, src, aux, dst);\n    moves.push_back(string(1, src) + " -> " + string(1, dst));\n    self(self, k - 1, aux, dst, src);\n};\nhanoi(hanoi, n, \'A\', \'C\', \'B\');\ncout << moves.size() << "\\n";\nfor (const string& m : moves) cout << m << "\\n";',
  explain='With 2 disks: move disk 1 to B, disk 2 to C, then disk 1 from B to C (3 moves).'),

# ---------------------------------------------------------------- I8: stacks-and-queues (50 XP)
P('valid-parentheses', 'Valid Parentheses', 'i08-stacks-and-queues', 86, 50, ['stack', 'strings'],
  'Given a string `s` made up only of bracket characters `(`, `)`, `[`, `]`, `{`, `}`, determine whether every opening bracket is closed by the matching type in the correct nested order.\n\nPrint `Yes` if valid, otherwise `No`.',
  'One line containing `s`.',
  'Print `Yes` or `No`.',
  '1 <= len(s) <= 10^4',
  [('line', 's')],
  [
      '{[()]}',
      '([)]',
      '(',
      '()[]{}',
      '((()))]',
      _make_parens_large(),
  ],
  's = input().strip()\nmatch = {")": "(", "]": "[", "}": "{"}\nst = []\nok = True\nfor ch in s:\n    if ch in "([{":\n        st.append(ch)\n    else:\n        if not st or st[-1] != match[ch]:\n            ok = False\n            break\n        st.pop()\nprint("Yes" if ok and not st else "No")\n',
  JS_IN + "const s = lines[0].trim();\nconst match = { ')': '(', ']': '[', '}': '{' };\nconst st = [];\nlet ok = true;\nfor (let i = 0; i < s.length; i++) {\n  const ch = s[i];\n  if (ch === '(' || ch === '[' || ch === '{') st.push(ch);\n  else {\n    if (st.length === 0 || st[st.length - 1] !== match[ch]) { ok = false; break; }\n    st.pop();\n  }\n}\nconsole.log(ok && st.length === 0 ? 'Yes' : 'No');\n",
  'string s;\ncin >> s;\nstack<char> st;\nbool ok = true;\nfor (char ch : s) {\n    if (ch == \'(\' || ch == \'[\' || ch == \'{\') {\n        st.push(ch);\n    } else {\n        char need = (ch == \')\') ? \'(\' : (ch == \']\' ? \'[\' : \'{\');\n        if (st.empty() || st.top() != need) { ok = false; break; }\n        st.pop();\n    }\n}\ncout << (ok && st.empty() ? "Yes" : "No") << endl;',
  explain='Innermost () closes first, then [], then {}.'),

P('next-greater-element', 'Next Greater Element', 'i08-stacks-and-queues', 87, 50, ['stack', 'arrays'],
  'For each element `nums[i]` in an array of `n` integers, find the **first element strictly to its right** that is strictly greater than `nums[i]`. If no such element exists, its answer is `-1`.\n\nUse a monotonic stack to solve this in `O(n)` time.',
  'Line 1: integer `n`.\nLine 2: `n` space-separated integers.',
  'One line of `n` space-separated integers.',
  '1 <= n <= 10^4\n-10^9 <= nums[i] <= 10^9',
  [('intlist', ['n', 'nums'])],
  [
      '5\n4 5 2 25 7',
      '4\n9 7 5 3',
      '1\n10',
      '5\n3 3 3 5 3',
      '5\n-5 -2 -4 -1 -3',
      f'{len(_large_arr_4k)}\n' + ' '.join(str(x) for x in _large_arr_4k),
  ],
  'n = int(input())\nnums = list(map(int, input().split()))\nans = [-1] * n\nst = []\nfor i, x in enumerate(nums):\n    while st and nums[st[-1]] < x:\n        ans[st.pop()] = x\n    st.append(i)\nprint(*ans)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nconst ans = new Array(n).fill(-1);\nconst st = [];\nfor (let i = 0; i < n; i++) {\n  while (st.length > 0 && nums[st[st.length - 1]] < nums[i]) {\n    ans[st.pop()] = nums[i];\n  }\n  st.push(i);\n}\nconsole.log(ans.join(' '));\n",
  'long long n;\ncin >> n;\nvector<long long> nums(n), ans(n, -1);\nfor (long long i = 0; i < n; i++) cin >> nums[i];\nstack<long long> st;\nfor (long long i = 0; i < n; i++) {\n    while (!st.empty() && nums[st.top()] < nums[i]) {\n        ans[st.top()] = nums[i];\n        st.pop();\n    }\n    st.push(i);\n}\nfor (long long i = 0; i < n; i++) {\n    if (i > 0) cout << " ";\n    cout << ans[i];\n}\ncout << endl;',
  explain='Next greater than 4 is 5; for 5 is 25; for 2 is 25; 25 and 7 have none (-1).'),

P('evaluate-postfix-expression', 'Evaluate a Postfix Expression', 'i08-stacks-and-queues', 88, 50, ['stack', 'math'],
  'Evaluate a valid arithmetic expression in **postfix (Reverse Polish) notation** where tokens are separated by spaces. Supported operators are `+`, `-`, `*`, and `/`.\n\nDivision `/` truncates toward zero (for example `-7 / 3 = -2`).',
  'One line containing space-separated integer literals and operators (`+`, `-`, `*`, `/`).',
  'One integer: the value of the expression.',
  '1 <= number of tokens <= 1000\nIntermediate and final values stay within [-10^9, 10^9]',
  [('words', 'tokens')],
  [
      '2 1 + 3 *',
      '4 13 5 / +',
      '-7 3 /',
      '42',
      '10 6 9 3 + -11 * / * 17 + 5 +',
      '1 ' + ' '.join('2 +' for _ in range(400)),
  ],
  'tokens = input().split()\nst = []\nfor tok in tokens:\n    if tok in ("+", "-", "*", "/"):\n        b = st.pop()\n        a = st.pop()\n        if tok == "+":\n            st.append(a + b)\n        elif tok == "-":\n            st.append(a - b)\n        elif tok == "*":\n            st.append(a * b)\n        else:\n            q = abs(a) // abs(b)\n            st.append(-q if (a < 0) ^ (b < 0) else q)\n    else:\n        st.append(int(tok))\nprint(st[0])\n',
  JS_IN + "const tokens = lines[0].trim().split(/\\s+/);\nconst st = [];\nfor (let i = 0; i < tokens.length; i++) {\n  const tok = tokens[i];\n  if (tok === '+' || tok === '-' || tok === '*' || tok === '/') {\n    const b = st.pop(), a = st.pop();\n    if (tok === '+') st.push(a + b);\n    else if (tok === '-') st.push(a - b);\n    else if (tok === '*') st.push(a * b);\n    else {\n      const res = Math.trunc(a / b);\n      st.push(res === 0 ? 0 : res);\n    }\n  } else {\n    st.push(Number(tok));\n  }\n}\nconsole.log(st[0]);\n",
  'string line;\ngetline(cin >> ws, line);\nistringstream iss(line);\nstring tok;\nstack<long long> st;\nwhile (iss >> tok) {\n    if (tok == "+" || tok == "-" || tok == "*" || tok == "/") {\n        long long b = st.top(); st.pop();\n        long long a = st.top(); st.pop();\n        if (tok == "+") st.push(a + b);\n        else if (tok == "-") st.push(a - b);\n        else if (tok == "*") st.push(a * b);\n        else st.push(a / b);\n    } else {\n        st.push(stoll(tok));\n    }\n}\ncout << st.top() << endl;',
  explain='(2 + 1) * 3 = 9.'),

P('simulate-a-queue', 'Simulate a Queue', 'i08-stacks-and-queues', 89, 50, ['queue', 'simulation'],
  'Process `q` operations on a FIFO integer queue:\n- `PUSH x`: insert integer `x` at the back (produces no output)\n- `POP`: remove the front element and print it, or print `EMPTY` if empty\n- `FRONT`: print the front element without removing it, or print `EMPTY` if empty\n- `SIZE`: print the current number of elements in the queue',
  'Line 1: integer `q`.\nNext `q` lines: one command per line.',
  'One line per `POP`, `FRONT`, and `SIZE` command.',
  '1 <= q <= 5000\n-10^6 <= x <= 10^6',
  [],
  [
      '7\nPUSH 10\nPUSH 20\nFRONT\nPOP\nSIZE\nPOP\nPOP',
      '4\nSIZE\nFRONT\nPOP\nPUSH 5',
      '5\nPUSH -3\nFRONT\nPUSH 8\nPOP\nFRONT',
      '6\nPUSH 1\nPOP\nPUSH 2\nPOP\nSIZE\nFRONT',
      '5\nPUSH 100\nPUSH 200\nSIZE\nPOP\nSIZE',
      _make_queue_large(),
  ],
  'import sys\nfrom collections import deque\nlines = sys.stdin.read().splitlines()\nq = int(lines[0])\ndq = deque()\nout = []\nfor i in range(1, q + 1):\n    parts = lines[i].split()\n    cmd = parts[0]\n    if cmd == "PUSH":\n        dq.append(parts[1])\n    elif cmd == "POP":\n        out.append(dq.popleft() if dq else "EMPTY")\n    elif cmd == "FRONT":\n        out.append(dq[0] if dq else "EMPTY")\n    elif cmd == "SIZE":\n        out.append(str(len(dq)))\nif out:\n    print("\\n".join(out))\n',
  JS_IN + "const q = parseInt(lines[0], 10);\nconst arr = [];\nlet head = 0;\nconst out = [];\nfor (let i = 1; i <= q; i++) {\n  const parts = lines[i].trim().split(/\\s+/);\n  const cmd = parts[0];\n  if (cmd === 'PUSH') {\n    arr.push(parts[1]);\n  } else if (cmd === 'POP') {\n    out.push(head < arr.length ? arr[head++] : 'EMPTY');\n  } else if (cmd === 'FRONT') {\n    out.push(head < arr.length ? arr[head] : 'EMPTY');\n  } else if (cmd === 'SIZE') {\n    out.push(String(arr.length - head));\n  }\n}\nif (out.length > 0) console.log(out.join('\\n'));\n",
  'long long q;\ncin >> q;\nqueue<long long> dq;\nfor (long long i = 0; i < q; i++) {\n    string cmd;\n    cin >> cmd;\n    if (cmd == "PUSH") {\n        long long x; cin >> x;\n        dq.push(x);\n    } else if (cmd == "POP") {\n        if (dq.empty()) cout << "EMPTY\\n";\n        else { cout << dq.front() << "\\n"; dq.pop(); }\n    } else if (cmd == "FRONT") {\n        if (dq.empty()) cout << "EMPTY\\n";\n        else cout << dq.front() << "\\n";\n    } else if (cmd == "SIZE") {\n        cout << dq.size() << "\\n";\n    }\n}',
  explain='PUSH 10, PUSH 20 -> FRONT prints 10, POP prints 10, SIZE prints 1, POP prints 20, final POP prints EMPTY.',
  starters_override=override_lines_block('q', 'commands')),

P('daily-temperatures', 'Daily Temperatures', 'i08-stacks-and-queues', 90, 50, ['stack', 'arrays'],
  'Given `n` daily temperatures, determine for each day `i` how many days you must wait after day `i` to reach a strictly warmer temperature (`temps[j] > temps[i]`). If no future day is warmer, print `0` for that day.',
  'Line 1: integer `n`.\nLine 2: `n` space-separated integers.',
  'One line of `n` space-separated integers.',
  '1 <= n <= 10^4\n-100 <= temps[i] <= 200',
  [('intlist', ['n', 'temps'])],
  [
      '8\n73 74 75 71 69 72 76 73',
      '4\n30 30 30 30',
      '1\n25',
      '5\n90 80 70 60 50',
      '5\n-10 -5 -5 0 2',
      f'{len(_large_arr_4k)}\n' + ' '.join(str(x % 150) for x in _large_arr_4k),
  ],
  'n = int(input())\ntemps = list(map(int, input().split()))\nans = [0] * n\nst = []\nfor i, t in enumerate(temps):\n    while st and temps[st[-1]] < t:\n        idx = st.pop()\n        ans[idx] = i - idx\n    st.append(i)\nprint(*ans)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst temps = lines[1].trim().split(/\\s+/).map(Number);\nconst ans = new Array(n).fill(0);\nconst st = [];\nfor (let i = 0; i < n; i++) {\n  while (st.length > 0 && temps[st[st.length - 1]] < temps[i]) {\n    const idx = st.pop();\n    ans[idx] = i - idx;\n  }\n  st.push(i);\n}\nconsole.log(ans.join(' '));\n",
  'long long n;\ncin >> n;\nvector<long long> temps(n), ans(n, 0);\nfor (long long i = 0; i < n; i++) cin >> temps[i];\nstack<long long> st;\nfor (long long i = 0; i < n; i++) {\n    while (!st.empty() && temps[st.top()] < temps[i]) {\n        ans[st.top()] = i - st.top();\n        st.pop();\n    }\n    st.push(i);\n}\nfor (long long i = 0; i < n; i++) {\n    if (i > 0) cout << " ";\n    cout << ans[i];\n}\ncout << endl;',
  explain='From 73 (day 0), day 1 has 74 -> wait 1 day. From 75 (day 2), day 6 has 76 -> wait 4 days.'),

# ---------------------------------------------------------------- I9: number-theory (55 XP)
P('count-primes-sieve', 'Count Primes with a Sieve', 'i09-number-theory', 91, 55, ['number-theory', 'math', 'sieve'],
  'Given an integer `n`, count how many prime numbers are **less than or equal to `n`** using the Sieve of Eratosthenes.',
  'One integer `n`.',
  'One integer: the count of primes `<= n`.',
  '0 <= n <= 200000',
  [('int', 'n')],
  ['10', '0', '1', '2', '100', '200000'],
  'n = int(input())\nif n < 2:\n    print(0)\nelse:\n    is_p = bytearray([1]) * (n + 1)\n    is_p[0] = is_p[1] = 0\n    p = 2\n    while p * p <= n:\n        if is_p[p]:\n            is_p[p * p:n + 1:p] = bytearray(len(range(p * p, n + 1, p)))\n        p += 1\n    print(sum(is_p))\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nif (n < 2) {\n  console.log(0);\n} else {\n  const isP = new Uint8Array(n + 1);\n  isP.fill(1);\n  isP[0] = 0; isP[1] = 0;\n  for (let p = 2; p * p <= n; p++) {\n    if (isP[p]) {\n      for (let m = p * p; m <= n; m += p) isP[m] = 0;\n    }\n  }\n  let cnt = 0;\n  for (let i = 2; i <= n; i++) if (isP[i]) cnt++;\n  console.log(cnt);\n}\n",
  'long long n;\ncin >> n;\nif (n < 2) {\n    cout << 0 << endl;\n} else {\n    vector<char> isP(n + 1, 1);\n    isP[0] = isP[1] = 0;\n    for (long long p = 2; p * p <= n; p++) {\n        if (isP[p]) {\n            for (long long m = p * p; m <= n; m += p) isP[m] = 0;\n        }\n    }\n    long long cnt = 0;\n    for (long long i = 2; i <= n; i++) if (isP[i]) cnt++;\n    cout << cnt << endl;\n}',
  explain='Primes <= 10 are 2, 3, 5, and 7 -> 4 primes.'),

P('prime-factorization', 'Prime Factorization', 'i09-number-theory', 92, 55, ['number-theory', 'math'],
  'Given an integer `n >= 2`, find its prime factorization and print all prime factors in **non-decreasing order** (including repeated factors) separated by spaces.',
  'One integer `n`.',
  'One line with the prime factors of `n` in non-decreasing order, separated by spaces.',
  '2 <= n <= 10^9',
  [('int', 'n')],
  ['60', '2', '17', '64', '360', '999999937'],
  'n = int(input())\nfactors = []\nd = 2\nwhile d * d <= n:\n    while n % d == 0:\n        factors.append(d)\n        n //= d\n    d += 1 if d == 2 else 2\nif n > 1:\n    factors.append(n)\nprint(*factors)\n',
  JS_IN + "let n = parseInt(lines[0], 10);\nconst factors = [];\nwhile (n % 2 === 0) { factors.push(2); n /= 2; }\nfor (let d = 3; d * d <= n; d += 2) {\n  while (n % d === 0) { factors.push(d); n /= d; }\n}\nif (n > 1) factors.push(n);\nconsole.log(factors.join(' '));\n",
  'long long n;\ncin >> n;\nvector<long long> factors;\nwhile (n % 2 == 0) { factors.push_back(2); n /= 2; }\nfor (long long d = 3; d * d <= n; d += 2) {\n    while (n % d == 0) { factors.push_back(d); n /= d; }\n}\nif (n > 1) factors.push_back(n);\nfor (size_t i = 0; i < factors.size(); i++) {\n    if (i > 0) cout << " ";\n    cout << factors[i];\n}\ncout << endl;',
  explain='60 = 2 * 2 * 3 * 5.'),

P('lcm-of-an-array', 'LCM of an Array', 'i09-number-theory', 93, 55, ['number-theory', 'math', 'arrays'],
  'Given `n` positive integers, compute their **Least Common Multiple (LCM)** — the smallest positive integer divisible by every element in the array.\n\nThe answer is guaranteed to be at most `10^14`.',
  'Line 1: integer `n`.\nLine 2: `n` positive integers.',
  'One integer: the LCM of the array.',
  '1 <= n <= 20\n1 <= nums[i] <= 10^4\nLCM <= 10^14',
  [('intlist', ['n', 'nums'])],
  [
      '3\n4 6 8',
      '1\n17',
      '4\n1 1 1 1',
      '5\n2 3 5 7 11',
      '4\n12 18 24 36',
      '10\n2 3 4 5 6 7 8 9 10 12',
  ],
  'def gcd(a, b):\n    while b:\n        a, b = b, a % b\n    return a\n\nn = int(input())\nnums = list(map(int, input().split()))\nans = nums[0]\nfor x in nums[1:]:\n    ans = (ans // gcd(ans, x)) * x\nprint(ans)\n',
  JS_IN + "function gcd(a, b) {\n  while (b !== 0) { const t = a % b; a = b; b = t; }\n  return a;\n}\nconst n = parseInt(lines[0], 10);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nlet ans = nums[0];\nfor (let i = 1; i < n; i++) {\n  ans = (ans / gcd(ans, nums[i])) * nums[i];\n}\nconsole.log(ans);\n",
  'long long gcd_ll(long long a, long long b) {\n    while (b != 0) { long long t = a % b; a = b; b = t; }\n    return a;\n}\n' if False else 'auto gcd_ll = [](long long a, long long b) {\n    while (b != 0) { long long t = a % b; a = b; b = t; }\n    return a;\n};\nlong long n;\ncin >> n;\nlong long ans;\ncin >> ans;\nfor (long long i = 1; i < n; i++) {\n    long long x;\n    cin >> x;\n    ans = (ans / gcd_ll(ans, x)) * x;\n}\ncout << ans << endl;',
  explain='24 is the smallest positive integer divisible by 4, 6, and 8.'),

P('modular-exponentiation', 'Modular Exponentiation', 'i09-number-theory', 94, 55, ['number-theory', 'math'],
  'Compute `(a^b) mod m` efficiently in `O(log b)` time. Assume `0^0 = 1`, and remember that if `m = 1` the result is `0`.',
  'One line with three integers `a`, `b`, and `m`.',
  'One integer: `(a^b) % m`.',
  '0 <= a <= 10^9\n0 <= b <= 10^12\n1 <= m <= 10^7',
  [('ints', ['a', 'b', 'm'])],
  [
      '3 4 5',
      '2 10 1000',
      '5 100 1',
      '0 0 7',
      '0 50 7',
      '987654321 1000000000000 9999991',
  ],
  'a, b, m = map(int, input().split())\nres = 1 % m\nbase = a % m\nwhile b > 0:\n    if b & 1:\n        res = (res * base) % m\n    base = (base * base) % m\n    b >>= 1\nprint(res)\n',
  JS_IN + "let [a, b, m] = lines[0].trim().split(/\\s+/).map(Number);\nlet res = 1 % m;\nlet base = a % m;\nwhile (b > 0) {\n  if (b % 2 === 1) res = (res * base) % m;\n  base = (base * base) % m;\n  b = Math.floor(b / 2);\n}\nconsole.log(res);\n",
  'long long a, b, m;\ncin >> a >> b >> m;\nlong long res = 1 % m;\nlong long base = a % m;\nwhile (b > 0) {\n    if (b & 1) res = (res * base) % m;\n    base = (base * base) % m;\n    b >>= 1;\n}\ncout << res << endl;',
  explain='3^4 = 81, and 81 % 5 = 1.'),

P('trailing-zeros-factorial', 'Trailing Zeros of a Factorial', 'i09-number-theory', 95, 55, ['number-theory', 'math'],
  'Given a non-negative integer `n`, count how many trailing `0` digits appear at the end of `n!` (the factorial of `n`) without computing `n!` directly.',
  'One integer `n`.',
  'One integer: the number of trailing zeros in `n!`.',
  '0 <= n <= 10^12',
  [('int', 'n')],
  ['25', '4', '0', '5', '100', '1000000000000'],
  'n = int(input())\nzeros = 0\np = 5\nwhile p <= n:\n    zeros += n // p\n    p *= 5\nprint(zeros)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nlet zeros = 0;\nlet p = 5;\nwhile (p <= n) {\n  zeros += Math.floor(n / p);\n  p *= 5;\n}\nconsole.log(zeros);\n",
  'long long n;\ncin >> n;\nlong long zeros = 0;\nlong long p = 5;\nwhile (p <= n) {\n    zeros += n / p;\n    if (p > n / 5) break;\n    p *= 5;\n}\ncout << zeros << endl;',
  explain='25 // 5 + 25 // 25 = 5 + 1 = 6 trailing zeros in 25!.'),

# ---------------------------------------------------------------- I10: greedy-and-simulation (60 XP)
P('greedy-coin-change', 'Greedy Coin Change', 'i10-greedy-and-simulation', 96, 60, ['greedy', 'arrays'],
  'Given `n` distinct positive coin denominations (sorted ascending) and a target `amount`, apply the **greedy coin strategy**: at each step, pick the largest coin denomination that is less than or equal to the remaining amount.\n\nPrint the total number of coins picked if `amount` reaches `0`, or `-1` if the greedy strategy gets stuck (including when `amount > 0` has no fitting coin).',
  'Line 1: two integers `n` and `amount`.\nLine 2: `n` strictly increasing positive coin values.',
  'One integer: number of coins picked greedily, or `-1`.',
  '1 <= n <= 100\n0 <= amount <= 10^9\n1 <= coins[i] <= 10^6',
  [],
  [
      '4 63\n1 5 10 25',
      '3 6\n2 4 5',
      '3 0\n2 5 10',
      '2 3\n4 7',
      '5 999999999\n1 5 10 25 100',
      '4 80\n1 10 25 50',
  ],
  'n, amount = map(int, input().split())\ncoins = list(map(int, input().split()))\ncount = 0\nfor c in reversed(coins):\n    if amount >= c:\n        take = amount // c\n        count += take\n        amount -= take * c\nprint(count if amount == 0 else -1)\n',
  JS_IN + "const [n, initAmount] = lines[0].trim().split(/\\s+/).map(Number);\nconst coins = lines[1].trim().split(/\\s+/).map(Number);\nlet amount = initAmount, count = 0;\nfor (let i = n - 1; i >= 0; i--) {\n  if (amount >= coins[i]) {\n    const take = Math.floor(amount / coins[i]);\n    count += take;\n    amount -= take * coins[i];\n  }\n}\nconsole.log(amount === 0 ? count : -1);\n",
  'long long n, amount;\ncin >> n >> amount;\nvector<long long> coins(n);\nfor (long long i = 0; i < n; i++) cin >> coins[i];\nlong long count = 0;\nfor (long long i = n - 1; i >= 0; i--) {\n    if (amount >= coins[i]) {\n        long long take = amount / coins[i];\n        count += take;\n        amount -= take * coins[i];\n    }\n}\ncout << (amount == 0 ? count : -1) << endl;',
  explain='63 = 25 + 25 + 10 + 1 + 1 + 1 -> 6 coins.',
  starters_override=override_n_k_list('amount', 'coins')),

P('activity-selection', 'Activity Selection', 'i10-greedy-and-simulation', 97, 60, ['greedy', 'sorting'],
  'You are given `n` intervals `[start, end)` representing activities. Two activities do not overlap if one ends at or before the other starts (`prev_end <= next_start`).\n\nFind the **maximum number of non-overlapping activities** you can schedule.',
  'Line 1: integer `n`.\nNext `n` lines: two integers `start` and `end`.',
  'One integer: the maximum number of compatible activities.',
  '1 <= n <= 5000\n0 <= start < end <= 10^9',
  [],
  [
      '5\n1 4\n2 3\n3 5\n0 6\n5 7',
      '3\n1 10\n2 10\n3 10',
      '1\n0 5',
      '4\n0 2\n2 4\n4 6\n6 8',
      '4\n5 9\n1 3\n3 5\n2 4',
      _make_activities_large(),
  ],
  'import sys\nlines = sys.stdin.read().splitlines()\nn = int(lines[0])\nacts = [tuple(map(int, lines[i].split())) for i in range(1, n + 1)]\nacts.sort(key=lambda x: (x[1], x[0]))\ncnt = 0\nlast_end = -1\nfor s, e in acts:\n    if s >= last_end:\n        cnt += 1\n        last_end = e\nprint(cnt)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst acts = [];\nfor (let i = 1; i <= n; i++) {\n  const p = lines[i].trim().split(/\\s+/).map(Number);\n  acts.push([p[0], p[1]]);\n}\nacts.sort(function(a, b) { return a[1] !== b[1] ? a[1] - b[1] : a[0] - b[0]; });\nlet cnt = 0, lastEnd = -1;\nfor (let i = 0; i < n; i++) {\n  if (acts[i][0] >= lastEnd) { cnt++; lastEnd = acts[i][1]; }\n}\nconsole.log(cnt);\n",
  'long long n;\ncin >> n;\nvector<pair<long long, long long>> acts(n);\nfor (long long i = 0; i < n; i++) cin >> acts[i].second >> acts[i].first;\nsort(acts.begin(), acts.end());\nlong long cnt = 0, lastEnd = -1;\nfor (const auto& p : acts) {\n    if (p.second >= lastEnd) {\n        cnt++;\n        lastEnd = p.first;\n    }\n}\ncout << cnt << endl;',
  explain='Pick [2,3], [3,5], and [5,7] -> 3 activities.',
  starters_override=override_pair_lines('n', 'activities')),

P('jump-game', 'Jump Game', 'i10-greedy-and-simulation', 98, 60, ['greedy', 'arrays'],
  'You are given an array `nums` of `n` non-negative integers where `nums[i]` is the maximum jump length forward from index `i`. Starting at index `0`, determine whether you can reach the last index `n - 1`.\n\nPrint `Yes` or `No`.',
  'Line 1: integer `n`.\nLine 2: `n` non-negative integers.',
  'Print `Yes` or `No`.',
  '1 <= n <= 10^4\n0 <= nums[i] <= 10^5',
  [('intlist', ['n', 'nums'])],
  [
      '5\n2 3 1 1 4',
      '5\n3 2 1 0 4',
      '1\n0',
      '2\n0 5',
      '6\n2 0 0 1 1 0',
      f'{len(_large_jump)}\n' + ' '.join(str(x) for x in _large_jump),
  ],
  'n = int(input())\nnums = list(map(int, input().split()))\nreach = 0\nfor i, step in enumerate(nums):\n    if i > reach:\n        break\n    if i + step > reach:\n        reach = i + step\nprint("Yes" if reach >= n - 1 else "No")\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nlet reach = 0;\nfor (let i = 0; i < n; i++) {\n  if (i > reach) break;\n  if (i + nums[i] > reach) reach = i + nums[i];\n}\nconsole.log(reach >= n - 1 ? 'Yes' : 'No');\n",
  'long long n;\ncin >> n;\nlong long reach = 0;\nfor (long long i = 0; i < n; i++) {\n    long long step;\n    cin >> step;\n    if (i <= reach && i + step > reach) reach = i + step;\n}\ncout << (reach >= n - 1 ? "Yes" : "No") << endl;',
  explain='From index 0 jump 1 step to index 1, then 3 steps to index 4.'),

P('josephus-problem', 'Josephus Problem', 'i10-greedy-and-simulation', 99, 60, ['math', 'simulation'],
  '`n` people numbered `1` to `n` stand in a circle. Starting from person `1`, count `k` people clockwise and eliminate the `k`-th person, then resume counting from the next person.\n\nPrint the **1-based number** of the last remaining survivor.',
  'One line with two integers `n` and `k`.',
  'One integer: the 1-based index of the survivor.',
  '1 <= n <= 10^4\n1 <= k <= 10^9',
  [('ints', ['n', 'k'])],
  ['5 2', '1 100', '7 3', '6 1', '10 17', '10000 1000000000'],
  'n, k = map(int, input().split())\nsurv = 0\nfor i in range(2, n + 1):\n    surv = (surv + k) % i\nprint(surv + 1)\n',
  JS_IN + "const [n, k] = lines[0].trim().split(/\\s+/).map(Number);\nlet surv = 0;\nfor (let i = 2; i <= n; i++) surv = (surv + k) % i;\nconsole.log(surv + 1);\n",
  'long long n, k;\ncin >> n >> k;\nlong long surv = 0;\nfor (long long i = 2; i <= n; i++) surv = (surv + k) % i;\ncout << (surv + 1) << endl;',
  explain='For 5 people with step 2, eliminations are 2, 4, 1, 5, leaving 3.'),

P('gas-station', 'Gas Station', 'i10-greedy-and-simulation', 100, 60, ['greedy', 'arrays'],
  'There are `n` gas stations along a circular route. Station `i` provides `gas[i]` fuel, and traveling from station `i` to `(i + 1) % n` consumes `cost[i]` fuel. You start with an empty tank.\n\nFind the **smallest 0-based starting index** from which you can travel around the entire circuit once in the clockwise direction, or `-1` if no valid starting station exists.',
  'Line 1: integer `n`.\nLine 2: `n` integers for `gas`.\nLine 3: `n` integers for `cost`.',
  'One integer: the smallest valid 0-based starting index, or `-1`.',
  '1 <= n <= 10^4\n0 <= gas[i], cost[i] <= 10^5',
  [],
  [
      '5\n1 2 3 4 5\n3 4 5 1 2',
      '3\n2 3 4\n3 4 3',
      '1\n5\n5',
      '1\n2\n3',
      '4\n3 1 4 2\n2 3 3 2',
      _make_gas_large(),
  ],
  'n = int(input())\ngas = list(map(int, input().split()))\ncost = list(map(int, input().split()))\ntotal = 0\nmin_pref = 0\nmin_idx = -1\nfor i in range(n):\n    total += gas[i] - cost[i]\n    if total < min_pref:\n        min_pref = total\n        min_idx = i\nif total < 0:\n    print(-1)\nelse:\n    print((min_idx + 1) % n)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst gas = lines[1].trim().split(/\\s+/).map(Number);\nconst cost = lines[2].trim().split(/\\s+/).map(Number);\nlet total = 0, minPref = 0, minIdx = -1;\nfor (let i = 0; i < n; i++) {\n  total += gas[i] - cost[i];\n  if (total < minPref) { minPref = total; minIdx = i; }\n}\nconsole.log(total < 0 ? -1 : (minIdx + 1) % n);\n",
  'long long n;\ncin >> n;\nvector<long long> gas(n), cost(n);\nfor (long long i = 0; i < n; i++) cin >> gas[i];\nfor (long long i = 0; i < n; i++) cin >> cost[i];\nlong long total = 0, minPref = 0, minIdx = -1;\nfor (long long i = 0; i < n; i++) {\n    total += gas[i] - cost[i];\n    if (total < minPref) { minPref = total; minIdx = i; }\n}\ncout << (total < 0 ? -1 : (minIdx + 1) % n) << endl;',
  explain='Starting at station 3 (gas 4, cost 1) leaves enough surplus to complete the circle.',
  starters_override=override_gas_station()),
]
