"""Batch 05: Expert, tier 5 (chapters E1 to E5), 25 challenges."""
import random

BATCH = 'batch05'

JS_IN = "const lines = require('fs').readFileSync('/dev/stdin', 'utf8').split('\\n');\n"
CPP_H = (
    '#include <iostream>\n#include <string>\n#include <vector>\n'
    '#include <queue>\n#include <stack>\n#include <tuple>\n'
    '#include <algorithm>\n#include <cmath>\n#include <limits>\n'
    'using namespace std;\n\n'
)


def cpp(body):
    return (
        CPP_H
        + 'int main() {\n'
        + '    ios::sync_with_stdio(false);\n'
        + '    cin.tie(nullptr);\n'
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


def override_tree():
    return {
        'python': (
            'n = int(input())\n'
            'vals = list(map(int, input().split()))\n\n'
            '# Level-order values (-1 means no node). Build your tree and print(...) your answer.\n'
        ),
        'javascript': (
            "const fs = require('fs');\n"
            "const lines = fs.readFileSync('/dev/stdin', 'utf8').split('\\n');\n"
            'const n = parseInt(lines[0], 10);\n'
            "const vals = (lines[1] || '').trim().split(/\\s+/).filter(Boolean).map(Number);\n\n"
            '// Level-order values (-1 means no node). Build your tree and console.log(...) your answer.\n'
        ),
        'cpp': (
            '#include <iostream>\n#include <vector>\nusing namespace std;\n\n'
            'int main() {\n'
            '    long long n;\n'
            '    cin >> n;\n'
            '    vector<long long> vals(n);\n'
            '    for (long long i = 0; i < n; i++) cin >> vals[i];\n\n'
            '    // Level-order values (-1 means no node). Build your tree and print your answer.\n\n'
            '    return 0;\n}\n'
        ),
    }


def override_edges(weighted=False, extra_vars=()):
    extra_py = (', ' + ', '.join(extra_vars)) if extra_vars else ''
    extra_js = (', ' + ', '.join(extra_vars)) if extra_vars else ''
    extra_cp = (', ' + ', '.join(extra_vars)) if extra_vars else ''
    extra_cin = (' >> ' + ' >> '.join(extra_vars)) if extra_vars else ''
    edge_cols = 3 if weighted else 2
    return {
        'python': (
            f'n, m{extra_py} = map(int, input().split())\n'
            'edges = [tuple(map(int, input().split())) for _ in range(m)]\n\n'
            '# Write your code below. Use print(...) to show your answer.\n'
        ),
        'javascript': (
            "const fs = require('fs');\n"
            "const lines = fs.readFileSync('/dev/stdin', 'utf8').split('\\n');\n"
            f"const [n, m{extra_js}] = lines[0].trim().split(/\\s+/).map(Number);\n"
            'const edges = lines.slice(1, 1 + m).map(function(l) {\n'
            "  return l.trim().split(/\\s+/).map(Number);\n"
            '});\n\n'
            '// Write your code below. Use console.log(...) to show your answer.\n'
        ),
        'cpp': (
            '#include <iostream>\n#include <vector>\nusing namespace std;\n\n'
            'int main() {\n'
            f'    long long n, m{extra_cp};\n'
            f'    cin >> n >> m{extra_cin};\n'
            f'    vector<vector<long long>> edges(m, vector<long long>({edge_cols}));\n'
            f'    for (long long i = 0; i < m; i++) {{\n'
            + (
                '        cin >> edges[i][0] >> edges[i][1] >> edges[i][2];\n'
                if weighted
                else '        cin >> edges[i][0] >> edges[i][1];\n'
            )
            + '    }\n\n'
            '    // Write your code below. Use cout << ... << endl; to show your answer.\n\n'
            '    return 0;\n}\n'
        ),
    }


def override_grid():
    return {
        'python': (
            'r, c = map(int, input().split())\n'
            'grid = [list(map(int, input().split())) for _ in range(r)]\n\n'
            '# Write your code below. Use print(...) to show your answer.\n'
        ),
        'javascript': (
            "const fs = require('fs');\n"
            "const lines = fs.readFileSync('/dev/stdin', 'utf8').split('\\n');\n"
            "const [r, c] = lines[0].trim().split(/\\s+/).map(Number);\n"
            'const grid = lines.slice(1, 1 + r).map(function(l) {\n'
            "  return l.trim().split(/\\s+/).map(Number);\n"
            '});\n\n'
            '// Write your code below. Use console.log(...) to show your answer.\n'
        ),
        'cpp': (
            '#include <iostream>\n#include <vector>\nusing namespace std;\n\n'
            'int main() {\n'
            '    long long r, c;\n'
            '    cin >> r >> c;\n'
            '    vector<vector<long long>> grid(r, vector<long long>(c));\n'
            '    for (long long i = 0; i < r; i++)\n'
            '        for (long long j = 0; j < c; j++) cin >> grid[i][j];\n\n'
            '    // Write your code below. Use cout << ... << endl; to show your answer.\n\n'
            '    return 0;\n}\n'
        ),
    }


def override_apsp():
    return {
        'python': (
            'n, m, q = map(int, input().split())\n'
            'edges = [tuple(map(int, input().split())) for _ in range(m)]\n'
            'queries = [tuple(map(int, input().split())) for _ in range(q)]\n\n'
            '# Write your code below. Use print(...) to show your answer.\n'
        ),
        'javascript': (
            "const fs = require('fs');\n"
            "const lines = fs.readFileSync('/dev/stdin', 'utf8').split('\\n');\n"
            "const [n, m, q] = lines[0].trim().split(/\\s+/).map(Number);\n"
            "const edges = lines.slice(1, 1 + m).map(function(l) { return l.trim().split(/\\s+/).map(Number); });\n"
            "const queries = lines.slice(1 + m, 1 + m + q).map(function(l) { return l.trim().split(/\\s+/).map(Number); });\n\n"
            '// Write your code below. Use console.log(...) to show your answer.\n'
        ),
        'cpp': (
            '#include <iostream>\n#include <vector>\nusing namespace std;\n\n'
            'int main() {\n'
            '    long long n, m, q;\n'
            '    cin >> n >> m >> q;\n'
            '    vector<vector<long long>> edges(m, vector<long long>(3));\n'
            '    for (long long i = 0; i < m; i++) cin >> edges[i][0] >> edges[i][1] >> edges[i][2];\n'
            '    vector<vector<long long>> queries(q, vector<long long>(2));\n'
            '    for (long long i = 0; i < q; i++) cin >> queries[i][0] >> queries[i][1];\n\n'
            '    // Write your code below. Use cout << ... << endl; to show your answer.\n\n'
            '    return 0;\n}\n'
        ),
    }


def override_dsu_queries():
    return {
        'python': (
            'n, q = map(int, input().split())\n'
            'queries = [input().split() for _ in range(q)]\n\n'
            '# Write your code below. Use print(...) to show your answer.\n'
        ),
        'javascript': (
            "const fs = require('fs');\n"
            "const lines = fs.readFileSync('/dev/stdin', 'utf8').split('\\n');\n"
            "const [n, q] = lines[0].trim().split(/\\s+/).map(Number);\n"
            "const queries = lines.slice(1, 1 + q).map(function(l) { return l.trim().split(/\\s+/); });\n\n"
            '// Write your code below. Use console.log(...) to show your answer.\n'
        ),
        'cpp': (
            '#include <iostream>\n#include <string>\n#include <vector>\nusing namespace std;\n\n'
            'int main() {\n'
            '    long long n, q;\n'
            '    cin >> n >> q;\n'
            '    vector<string> ops(q);\n'
            '    vector<long long> us(q), vs(q);\n'
            '    for (long long i = 0; i < q; i++) cin >> ops[i] >> us[i] >> vs[i];\n\n'
            '    // Write your code below. Use cout << ... << endl; to show your answer.\n\n'
            '    return 0;\n}\n'
        ),
    }


def override_points():
    return {
        'python': (
            'n = int(input())\n'
            'points = [tuple(map(int, input().split())) for _ in range(n)]\n\n'
            '# Write your code below. Use print(...) to show your answer.\n'
        ),
        'javascript': (
            "const fs = require('fs');\n"
            "const lines = fs.readFileSync('/dev/stdin', 'utf8').split('\\n');\n"
            'const n = parseInt(lines[0], 10);\n'
            "const points = lines.slice(1, 1 + n).map(function(l) { return l.trim().split(/\\s+/).map(Number); });\n\n"
            '// Write your code below. Use console.log(...) to show your answer.\n'
        ),
        'cpp': (
            '#include <iostream>\n#include <vector>\n#include <utility>\nusing namespace std;\n\n'
            'int main() {\n'
            '    long long n;\n'
            '    cin >> n;\n'
            '    vector<pair<long long, long long>> points(n);\n'
            '    for (long long i = 0; i < n; i++) cin >> points[i].first >> points[i].second;\n\n'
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
    brute=None,
    time_limits=None,
):
    item = dict(
        slug=slug,
        title=title,
        chapter=chapter,
        stage='expert',
        tier=5,
        order=order,
        difficulty='hard',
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
    if brute is not None:
        item['brute'] = brute
    if time_limits is not None:
        item['time_limits'] = time_limits
    return item


_rng = random.Random(202605)


def _rand_ints(n, lo=1, hi=1000):
    return [_rng.randint(lo, hi) for _ in range(n)]


def _balanced_tree_arr(count, bst=False):
    if bst:
        vals = sorted(_rng.sample(range(1, count * 3), count))
        res = []
        # BFS order of sorted balanced BST via queue of (lo, hi)
        from collections import deque
        q = deque([(0, len(vals) - 1)])
        while q:
            lo, hi = q.popleft()
            if lo > hi:
                res.append(-1)
            else:
                mid = (lo + hi) // 2
                res.append(vals[mid])
                q.append((lo, mid - 1))
                q.append((mid + 1, hi))
        while res and res[-1] == -1:
            res.pop()
        return res
    vals = []
    for _ in range(count):
        vals.append(_rng.randint(1, 50000))
    return vals


def _fmt_tree(arr):
    return f'{len(arr)}\n' + ' '.join(str(x) for x in arr)


def _make_islands_grid(r, c, prob=0.45):
    rows = [' '.join('1' if _rng.random() < prob else '0' for _ in range(c)) for _ in range(r)]
    return f'{r} {c}\n' + '\n'.join(rows)


def _make_undirected_graph(n, m):
    edges = set()
    # Ensure spanning tree over half to connect nicely
    for v in range(2, n + 1):
        if len(edges) < m and _rng.random() < 0.7:
            u = _rng.randint(max(1, v - 10), v - 1)
            edges.add((u, v))
    while len(edges) < m:
        u = _rng.randint(1, n)
        v = _rng.randint(1, n)
        if u != v:
            a, b = (u, v) if u < v else (v, u)
            edges.add((a, b))
    elist = sorted(edges)
    return f'{n} {len(elist)}\n' + '\n'.join(f'{u} {v}' for u, v in elist)


def _make_bipartite_graph(n, m):
    left = list(range(1, n // 2 + 1))
    right = list(range(n // 2 + 1, n + 1))
    edges = set()
    while len(edges) < m:
        u = _rng.choice(left)
        v = _rng.choice(right)
        edges.add((u, v))
    elist = sorted(edges)
    return f'{n} {len(elist)}\n' + '\n'.join(f'{u} {v}' for u, v in elist)


def _make_weighted_graph(n, m, directed=True, max_w=1000):
    lines = [f'{n} {m}']
    for i in range(1, min(n, m) + 1):
        if i < n:
            lines.append(f'{i} {i + 1} {_rng.randint(1, max_w)}')
    while len(lines) <= m:
        u = _rng.randint(1, n)
        v = _rng.randint(1, n)
        if u != v:
            lines.append(f'{u} {v} {_rng.randint(1, max_w)}')
    return '\n'.join(lines[: m + 1])


def _make_large_dag(n, m):
    lines = [f'{n} {m}']
    for i in range(1, n):
        if len(lines) <= m:
            lines.append(f'{i} {i + 1}')
    while len(lines) <= m:
        u = _rng.randint(1, n - 1)
        v = _rng.randint(u + 1, min(n, u + 30))
        lines.append(f'{u} {v}')
    return '\n'.join(lines)


def _make_apsp_large():
    n, m, q = 110, 500, 3000
    lines = [f'{n} {m} {q}']
    for _ in range(m):
        u = _rng.randint(1, n)
        v = _rng.randint(1, n)
        if u == v:
            v = (u % n) + 1
        lines.append(f'{u} {v} {_rng.randint(1, 500)}')
    for _ in range(q):
        lines.append(f'{_rng.randint(1, n)} {_rng.randint(1, n)}')
    return '\n'.join(lines)


def _make_dsu_queries_large():
    n, q = 50000, 12000
    lines = [f'{n} {q}']
    for i in range(11000):
        lines.append(f'UNION {i + 1} {i + 2}')
    for _ in range(1000):
        u = _rng.randint(1, n)
        v = _rng.randint(1, n)
        lines.append(f'CONNECTED {u} {v}')
    return '\n'.join(lines)


def _make_redundant_large(n):
    lines = [f'{n} {n}']
    for i in range(1, n):
        lines.append(f'{i} {i + 1}')
    lines.append(f'1 {n}')
    return '\n'.join(lines)


def _make_points_large(n):
    lines = [str(n)]
    for _ in range(n):
        lines.append(f'{_rng.randint(-100000, 100000)} {_rng.randint(-100000, 100000)}')
    return '\n'.join(lines)


_large_split = _rand_ints(6000, 1, 5000)
_large_eat = _rand_ints(6000, 1, 10000000)
_large_stalls = sorted(_rng.sample(range(1, 20000000), 6000))
_large_weights = _rand_ints(6000, 1, 10000)

PROBLEMS = [
# ---------------------------------------------------------------- E1: binary search on answer (80 XP)
P('integer-square-root', 'Integer Square Root', 'e01-binary-search-on-answer', 101, 80, ['binary-search', 'math'],
  'Given a non-negative integer `n`, compute `floor(sqrt(n))` — the largest integer `r` such that `r * r <= n` — using binary search without relying on floating-point square roots.',
  'One integer `n`.',
  'One integer: `floor(sqrt(n))`.',
  '0 <= n <= 8 * 10^15',
  [('int', 'n')],
  ['16', '27', '0', '1', '2', '99999999', '1000000000000', '7999999999999999'],
  'n = int(input())\nif n < 2:\n    print(n)\nelse:\n    lo, hi = 1, min(n, 100000000)\n    ans = 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        if mid <= n // mid:\n            ans = mid\n            lo = mid + 1\n        else:\n            hi = mid - 1\n    print(ans)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nif (n < 2) {\n  console.log(n);\n} else {\n  let lo = 1, hi = Math.min(n, 100000000), ans = 1;\n  while (lo <= hi) {\n    const mid = Math.floor((lo + hi) / 2);\n    if (mid <= Math.floor(n / mid)) { ans = mid; lo = mid + 1; }\n    else hi = mid - 1;\n  }\n  console.log(ans);\n}\n",
  'long long n;\ncin >> n;\nif (n < 2) {\n    cout << n << "\\n";\n} else {\n    long long lo = 1, hi = min(n, 100000000LL), ans = 1;\n    while (lo <= hi) {\n        long long mid = lo + (hi - lo) / 2;\n        if (mid <= n / mid) { ans = mid; lo = mid + 1; }\n        else hi = mid - 1;\n    }\n    cout << ans << "\\n";\n}',
  explain='4 * 4 = 16 <= 16 and 5 * 5 = 25 > 16.',
  brute='n = int(input())\ni = 0\nwhile (i + 1) * (i + 1) <= n:\n    i += 1\nprint(i)\n'),

P('split-array-largest-sum', 'Split Array Largest Sum', 'e01-binary-search-on-answer', 102, 80, ['binary-search', 'greedy', 'arrays'],
  'Split an array of `n` non-negative integers into at most `k` non-empty contiguous subarrays so that the **largest sum among the subarrays** is as small as possible. Print that minimized largest sum.',
  'Line 1: two integers `n` and `k`.\nLine 2: `n` non-negative integers.',
  'One integer: the minimum possible maximum subarray sum.',
  '1 <= k <= n <= 10^4\n0 <= nums[i] <= 10^6',
  [],
  [
      '5 2\n7 2 5 10 8',
      '4 4\n1 4 4 2',
      '1 1\n42',
      '4 1\n3 9 2 6',
      '5 3\n0 0 0 0 0',
      '6 2\n1000000 1000000 1 1 1 1000000',
      '5 2\n2 3 1 2 4',
      f'{len(_large_split)} 50\n' + ' '.join(str(x) for x in _large_split),
  ],
  'n, k = map(int, input().split())\nnums = list(map(int, input().split()))\nlo, hi = max(nums), sum(nums)\nwhile lo < hi:\n    mid = (lo + hi) // 2\n    pieces, cur = 1, 0\n    for x in nums:\n        if cur + x > mid:\n            pieces += 1\n            cur = x\n        else:\n            cur += x\n    if pieces <= k:\n        hi = mid\n    else:\n        lo = mid + 1\nprint(lo)\n',
  JS_IN + "const [n, k] = lines[0].trim().split(/\\s+/).map(Number);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nlet lo = 0, hi = 0;\nfor (let i = 0; i < n; i++) { if (nums[i] > lo) lo = nums[i]; hi += nums[i]; }\nwhile (lo < hi) {\n  const mid = Math.floor((lo + hi) / 2);\n  let pieces = 1, cur = 0;\n  for (let i = 0; i < n; i++) {\n    if (cur + nums[i] > mid) { pieces++; cur = nums[i]; }\n    else cur += nums[i];\n  }\n  if (pieces <= k) hi = mid;\n  else lo = mid + 1;\n}\nconsole.log(lo);\n",
  'long long n, k;\ncin >> n >> k;\nvector<long long> nums(n);\nlong long lo = 0, hi = 0;\nfor (long long i = 0; i < n; i++) { cin >> nums[i]; lo = max(lo, nums[i]); hi += nums[i]; }\nwhile (lo < hi) {\n    long long mid = lo + (hi - lo) / 2;\n    long long pieces = 1, cur = 0;\n    for (long long x : nums) {\n        if (cur + x > mid) { pieces++; cur = x; }\n        else cur += x;\n    }\n    if (pieces <= k) hi = mid;\n    else lo = mid + 1;\n}\ncout << lo << "\\n";',
  explain='Splitting into [7, 2, 5] and [10, 8] gives sums 14 and 18 -> minimum largest sum is 18.',
  starters_override=override_n_k_list('k', 'nums')),

P('eating-speed', 'Eating Speed', 'e01-binary-search-on-answer', 103, 80, ['binary-search', 'math'],
  'You have `n` piles of snacks; pile `i` has `piles[i]` items. Each hour you choose one pile and eat up to `k` items from it (if a pile has fewer than `k` items, you finish that pile and wait for the next hour).\n\nFind the **minimum integer speed `k >= 1`** that allows you to finish all piles within `h` hours.',
  'Line 1: two integers `n` and `h`.\nLine 2: `n` positive integers.',
  'One integer: the minimum valid speed `k`.',
  '1 <= n <= 10^4\nn <= h <= 10^9\n1 <= piles[i] <= 10^8',
  [],
  [
      '4 8\n3 6 7 11',
      '5 5\n30 11 23 4 20',
      '1 1\n100',
      '1 100\n100',
      '5 6\n30 11 23 4 20',
      '3 10\n1 1 1',
      '4 4\n100000000 1 1 1',
      f'{len(_large_eat)} {len(_large_eat)}\n' + ' '.join(str(x) for x in _large_eat),
  ],
  'n, h = map(int, input().split())\npiles = list(map(int, input().split()))\nlo, hi = 1, max(piles)\nwhile lo < hi:\n    mid = (lo + hi) // 2\n    hrs = 0\n    for p in piles:\n        hrs += (p + mid - 1) // mid\n    if hrs <= h:\n        hi = mid\n    else:\n        lo = mid + 1\nprint(lo)\n',
  JS_IN + "const [n, h] = lines[0].trim().split(/\\s+/).map(Number);\nconst piles = lines[1].trim().split(/\\s+/).map(Number);\nlet lo = 1, hi = 1;\nfor (let i = 0; i < n; i++) if (piles[i] > hi) hi = piles[i];\nwhile (lo < hi) {\n  const mid = Math.floor((lo + hi) / 2);\n  let hrs = 0;\n  for (let i = 0; i < n; i++) hrs += Math.floor((piles[i] + mid - 1) / mid);\n  if (hrs <= h) hi = mid;\n  else lo = mid + 1;\n}\nconsole.log(lo);\n",
  'long long n, h;\ncin >> n >> h;\nvector<long long> piles(n);\nlong long lo = 1, hi = 1;\nfor (long long i = 0; i < n; i++) { cin >> piles[i]; hi = max(hi, piles[i]); }\nwhile (lo < hi) {\n    long long mid = lo + (hi - lo) / 2;\n    long long hrs = 0;\n    for (long long p : piles) hrs += (p + mid - 1) / mid;\n    if (hrs <= h) hi = mid;\n    else lo = mid + 1;\n}\ncout << lo << "\\n";',
  explain='At speed 4: ceil(3/4)+ceil(6/4)+ceil(7/4)+ceil(11/4) = 1+2+2+3 = 8 hours.',
  starters_override=override_n_k_list('h', 'piles'),
  brute='n, h = map(int, input().split())\npiles = list(map(int, input().split()))\nk = 1\nwhile True:\n    if sum((p + k - 1) // k for p in piles) <= h:\n        print(k)\n        break\n    k += 1\n'),

P('aggressive-cows', 'Aggressive Cows', 'e01-binary-search-on-answer', 104, 80, ['binary-search', 'greedy', 'sorting'],
  'Given `n` stall positions along a straight line and `c` cows (`2 <= c <= n`), assign cows to `c` distinct stalls such that the **minimum distance between any two cows** is as large as possible.',
  'Line 1: two integers `n` and `c`.\nLine 2: `n` integer stall positions.',
  'One integer: the largest possible minimum distance.',
  '2 <= c <= n <= 10^4\n0 <= pos[i] <= 10^9',
  [],
  [
      '5 3\n1 2 8 4 9',
      '3 3\n0 5 12',
      '2 2\n10 100',
      '4 2\n7 7 7 7',
      '6 4\n0 3 4 7 10 9',
      '5 2\n500 100 300 900 200',
      '5 3\n0 1000000000 500000000 250000000 750000000',
      f'{len(_large_stalls)} 200\n' + ' '.join(str(x) for x in _large_stalls),
  ],
  'n, c = map(int, input().split())\npos = sorted(map(int, input().split()))\nlo, hi = 0, pos[-1] - pos[0]\nans = 0\nwhile lo <= hi:\n    mid = (lo + hi) // 2\n    cnt = 1\n    last = pos[0]\n    for p in pos[1:]:\n        if p - last >= mid:\n            cnt += 1\n            last = p\n    if cnt >= c:\n        ans = mid\n        lo = mid + 1\n    else:\n        hi = mid - 1\nprint(ans)\n',
  JS_IN + "const [n, c] = lines[0].trim().split(/\\s+/).map(Number);\nconst pos = lines[1].trim().split(/\\s+/).map(Number).slice(0, n);\npos.sort(function(a, b) { return a - b; });\nlet lo = 0, hi = pos[n - 1] - pos[0], ans = 0;\nwhile (lo <= hi) {\n  const mid = Math.floor((lo + hi) / 2);\n  let cnt = 1, last = pos[0];\n  for (let i = 1; i < n; i++) {\n    if (pos[i] - last >= mid) { cnt++; last = pos[i]; }\n  }\n  if (cnt >= c) { ans = mid; lo = mid + 1; }\n  else hi = mid - 1;\n}\nconsole.log(ans);\n",
  'long long n, c;\ncin >> n >> c;\nvector<long long> pos(n);\nfor (long long i = 0; i < n; i++) cin >> pos[i];\nsort(pos.begin(), pos.end());\nlong long lo = 0, hi = pos.back() - pos.front(), ans = 0;\nwhile (lo <= hi) {\n    long long mid = lo + (hi - lo) / 2;\n    long long cnt = 1, last = pos[0];\n    for (long long i = 1; i < n; i++) {\n        if (pos[i] - last >= mid) { cnt++; last = pos[i]; }\n    }\n    if (cnt >= c) { ans = mid; lo = mid + 1; }\n    else hi = mid - 1;\n}\ncout << ans << "\\n";',
  explain='Placing cows at 1, 4, and 8 (or 9) achieves minimum gap 3.',
  starters_override=override_n_k_list('c', 'pos'),
  brute='n, c = map(int, input().split())\npos = sorted(map(int, input().split()))\nd = pos[-1] - pos[0]\nwhile d >= 0:\n    cnt, last = 1, pos[0]\n    for p in pos[1:]:\n        if p - last >= d:\n            cnt += 1\n            last = p\n    if cnt >= c:\n        print(d)\n        break\n    d -= 1\n'),

P('ship-packages-in-d-days', 'Ship Packages in D Days', 'e01-binary-search-on-answer', 105, 80, ['binary-search', 'greedy'],
  'Packages have weights `weights[0..n-1]` and must be loaded in **strict array order** onto a conveyor belt. Each day you load consecutive packages without exceeding ship capacity `cap`.\n\nFind the **minimum ship capacity** needed to deliver all packages within `d` days.',
  'Line 1: two integers `n` and `d`.\nLine 2: `n` positive integers.',
  'One integer: the minimum capacity.',
  '1 <= d <= n <= 10^4\n1 <= weights[i] <= 10^6',
  [],
  [
      '10 5\n1 2 3 4 5 6 7 8 9 10',
      '6 3\n3 2 2 4 1 4',
      '1 1\n50',
      '4 4\n5 10 3 8',
      '4 1\n5 10 3 8',
      '5 2\n10 20 30 40 50',
      '3 2\n1000000 1000000 1000000',
      f'{len(_large_weights)} 100\n' + ' '.join(str(x) for x in _large_weights),
  ],
  'n, d = map(int, input().split())\nw = list(map(int, input().split()))\nlo, hi = max(w), sum(w)\nwhile lo < hi:\n    mid = (lo + hi) // 2\n    days, cur = 1, 0\n    for x in w:\n        if cur + x > mid:\n            days += 1\n            cur = x\n        else:\n            cur += x\n    if days <= d:\n        hi = mid\n    else:\n        lo = mid + 1\nprint(lo)\n',
  JS_IN + "const [n, d] = lines[0].trim().split(/\\s+/).map(Number);\nconst w = lines[1].trim().split(/\\s+/).map(Number);\nlet lo = 0, hi = 0;\nfor (let i = 0; i < n; i++) { if (w[i] > lo) lo = w[i]; hi += w[i]; }\nwhile (lo < hi) {\n  const mid = Math.floor((lo + hi) / 2);\n  let days = 1, cur = 0;\n  for (let i = 0; i < n; i++) {\n    if (cur + w[i] > mid) { days++; cur = w[i]; }\n    else cur += w[i];\n  }\n  if (days <= d) hi = mid;\n  else lo = mid + 1;\n}\nconsole.log(lo);\n",
  'long long n, d;\ncin >> n >> d;\nvector<long long> w(n);\nlong long lo = 0, hi = 0;\nfor (long long i = 0; i < n; i++) { cin >> w[i]; lo = max(lo, w[i]); hi += w[i]; }\nwhile (lo < hi) {\n    long long mid = lo + (hi - lo) / 2;\n    long long days = 1, cur = 0;\n    for (long long x : w) {\n        if (cur + x > mid) { days++; cur = x; }\n        else cur += x;\n    }\n    if (days <= d) hi = mid;\n    else lo = mid + 1;\n}\ncout << lo << "\\n";',
  explain='Capacity 15 ships [1..5], [6,7], [8], [9], [10] in 5 days.',
  starters_override=override_n_k_list('d', 'weights'),
  brute='n, d = map(int, input().split())\nw = list(map(int, input().split()))\ncap = max(w)\nwhile True:\n    days, cur = 1, 0\n    for x in w:\n        if cur + x > cap:\n            days += 1\n            cur = x\n        else:\n            cur += x\n    if days <= d:\n        print(cap)\n        break\n    cap += 1\n'),

# ---------------------------------------------------------------- E2: binary trees (90 XP)
P('inorder-traversal', 'Inorder Traversal', 'e02-binary-trees', 106, 90, ['trees', 'dfs'],
  'Given a binary tree encoded in compact level-order format (`-1` denotes an empty child), print its **inorder traversal** (`left`, `root`, `right`) as space-separated node values. If the tree is empty (`vals[0] == -1`), print `-1`.',
  'Line 1: integer `n` (`1 <= n <= 10^4`).\nLine 2: `n` integers in level-order BFS sequence (`-1` for missing node).',
  'Space-separated inorder traversal values, or `-1` if empty.',
  '1 <= n <= 10^4\n0 <= node value <= 10^6 (or -1 for null)',
  [],
  [
      '5\n1 -1 2 3 -1',
      '7\n4 2 6 1 3 5 7',
      '1\n-1',
      '1\n42',
      '6\n10 20 -1 30 -1 40',
      '7\n1 2 3 -1 4 -1 5',
      '5\n9 -1 8 -1 7',
      _fmt_tree(_balanced_tree_arr(8000)),
  ],
  'from collections import deque\nn = int(input())\nvals = list(map(int, input().split()))\nif not vals or vals[0] == -1:\n    print(-1)\nelse:\n    left, right = [-1] * n, [-1] * n\n    q = deque([0])\n    idx = 1\n    while q and idx < n:\n        u = q.popleft()\n        if idx < n and vals[idx] != -1:\n            left[u] = idx\n            q.append(idx)\n        idx += 1\n        if idx < n and vals[idx] != -1:\n            right[u] = idx\n            q.append(idx)\n        idx += 1\n    res, st = [], []\n    cur = 0\n    while cur != -1 or st:\n        while cur != -1:\n            st.append(cur)\n            cur = left[cur]\n        cur = st.pop()\n        res.append(vals[cur])\n        cur = right[cur]\n    print(*res)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst vals = lines[1].trim().split(/\\s+/).map(Number);\nif (vals.length === 0 || vals[0] === -1) {\n  console.log(-1);\n} else {\n  const left = new Array(n).fill(-1), right = new Array(n).fill(-1);\n  const q = [0]; let qh = 0, idx = 1;\n  while (qh < q.length && idx < n) {\n    const u = q[qh++];\n    if (idx < n && vals[idx] !== -1) { left[u] = idx; q.push(idx); }\n    idx++;\n    if (idx < n && vals[idx] !== -1) { right[u] = idx; q.push(idx); }\n    idx++;\n  }\n  const res = [], st = []; let cur = 0;\n  while (cur !== -1 || st.length > 0) {\n    while (cur !== -1) { st.push(cur); cur = left[cur]; }\n    cur = st.pop();\n    res.push(vals[cur]);\n    cur = right[cur];\n  }\n  console.log(res.join(' '));\n}\n",
  'long long n;\ncin >> n;\nvector<long long> vals(n);\nfor (long long i = 0; i < n; i++) cin >> vals[i];\nif (n == 0 || vals[0] == -1) {\n    cout << -1 << "\\n";\n} else {\n    vector<long long> left(n, -1), right(n, -1);\n    queue<long long> q; q.push(0);\n    long long idx = 1;\n    while (!q.empty() && idx < n) {\n        long long u = q.front(); q.pop();\n        if (idx < n && vals[idx] != -1) { left[u] = idx; q.push(idx); }\n        idx++;\n        if (idx < n && vals[idx] != -1) { right[u] = idx; q.push(idx); }\n        idx++;\n    }\n    vector<long long> res, st;\n    long long cur = 0;\n    while (cur != -1 || !st.empty()) {\n        while (cur != -1) { st.push_back(cur); cur = left[cur]; }\n        cur = st.back(); st.pop_back();\n        res.push_back(vals[cur]);\n        cur = right[cur];\n    }\n    for (size_t i = 0; i < res.size(); i++) {\n        if (i > 0) cout << " ";\n        cout << res[i];\n    }\n    cout << "\\n";\n}',
  explain='Root is 1 with no left child and right child 2 (left child 3) -> inorder 1 3 2.',
  starters_override=override_tree()),

P('maximum-depth', 'Maximum Depth', 'e02-binary-trees', 107, 90, ['trees', 'dfs'],
  'Given a binary tree in compact level-order format (`-1` means no node), find its **maximum depth** (the number of nodes along the longest root-to-leaf path; `0` if empty).',
  'Line 1: integer `n`.\nLine 2: `n` level-order integers (`-1` for null).',
  'One integer: the maximum depth.',
  '1 <= n <= 10^4\n0 <= node value <= 10^6 (or -1 for null)',
  [],
  [
      '7\n3 9 20 -1 -1 15 7',
      '1\n-1',
      '1\n10',
      '5\n1 2 -1 3 -1',
      '5\n1 -1 2 -1 3',
      '7\n1 2 3 4 -1 -1 5',
      '15\n' + ' '.join(str(i + 1) for i in range(15)),
      _fmt_tree(_balanced_tree_arr(8000)),
  ],
  'from collections import deque\nn = int(input())\nvals = list(map(int, input().split()))\nif not vals or vals[0] == -1:\n    print(0)\nelse:\n    left, right = [-1] * n, [-1] * n\n    q = deque([0])\n    idx = 1\n    while q and idx < n:\n        u = q.popleft()\n        if idx < n and vals[idx] != -1:\n            left[u] = idx\n            q.append(idx)\n        idx += 1\n        if idx < n and vals[idx] != -1:\n            right[u] = idx\n            q.append(idx)\n        idx += 1\n    depth = 0\n    lvl = deque([0])\n    while lvl:\n        depth += 1\n        for _ in range(len(lvl)):\n            u = lvl.popleft()\n            if left[u] != -1: lvl.append(left[u])\n            if right[u] != -1: lvl.append(right[u])\n    print(depth)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst vals = lines[1].trim().split(/\\s+/).map(Number);\nif (vals.length === 0 || vals[0] === -1) {\n  console.log(0);\n} else {\n  const left = new Array(n).fill(-1), right = new Array(n).fill(-1);\n  const q = [0]; let qh = 0, idx = 1;\n  while (qh < q.length && idx < n) {\n    const u = q[qh++];\n    if (idx < n && vals[idx] !== -1) { left[u] = idx; q.push(idx); }\n    idx++;\n    if (idx < n && vals[idx] !== -1) { right[u] = idx; q.push(idx); }\n    idx++;\n  }\n  let curLvl = [0], depth = 0;\n  while (curLvl.length > 0) {\n    depth++;\n    const nxt = [];\n    for (let i = 0; i < curLvl.length; i++) {\n      const u = curLvl[i];\n      if (left[u] !== -1) nxt.push(left[u]);\n      if (right[u] !== -1) nxt.push(right[u]);\n    }\n    curLvl = nxt;\n  }\n  console.log(depth);\n}\n",
  'long long n;\ncin >> n;\nvector<long long> vals(n);\nfor (long long i = 0; i < n; i++) cin >> vals[i];\nif (n == 0 || vals[0] == -1) {\n    cout << 0 << "\\n";\n} else {\n    vector<long long> left(n, -1), right(n, -1);\n    queue<long long> q; q.push(0);\n    long long idx = 1;\n    while (!q.empty() && idx < n) {\n        long long u = q.front(); q.pop();\n        if (idx < n && vals[idx] != -1) { left[u] = idx; q.push(idx); }\n        idx++;\n        if (idx < n && vals[idx] != -1) { right[u] = idx; q.push(idx); }\n        idx++;\n    }\n    queue<long long> bfs; bfs.push(0);\n    long long depth = 0;\n    while (!bfs.empty()) {\n        depth++;\n        size_t sz = bfs.size();\n        for (size_t i = 0; i < sz; i++) {\n            long long u = bfs.front(); bfs.pop();\n            if (left[u] != -1) bfs.push(left[u]);\n            if (right[u] != -1) bfs.push(right[u]);\n        }\n    }\n    cout << depth << "\\n";\n}',
  explain='Levels: [3], [9, 20], [15, 7] -> depth 3.',
  starters_override=override_tree()),

P('level-order-traversal', 'Level Order Traversal', 'e02-binary-trees', 108, 90, ['trees', 'bfs'],
  'Given a binary tree in compact level-order format (`-1` means no node), print each tree level on its own line from top to bottom, with node values on each level separated by spaces. If empty, print `-1`.',
  'Line 1: integer `n`.\nLine 2: `n` level-order integers (`-1` for null).',
  'One line per level with space-separated node values, or `-1` if empty.',
  '1 <= n <= 10^4\n0 <= node value <= 10^6 (or -1 for null)',
  [],
  [
      '7\n3 9 20 -1 -1 15 7',
      '1\n-1',
      '1\n7',
      '7\n1 2 3 4 5 6 7',
      '6\n10 20 -1 30 -1 40',
      '4\n5 -1 8 9',
      '7\n100 50 150 25 -1 -1 200',
      _fmt_tree(_balanced_tree_arr(8000)),
  ],
  'from collections import deque\nn = int(input())\nvals = list(map(int, input().split()))\nif not vals or vals[0] == -1:\n    print(-1)\nelse:\n    left, right = [-1] * n, [-1] * n\n    q = deque([0])\n    idx = 1\n    while q and idx < n:\n        u = q.popleft()\n        if idx < n and vals[idx] != -1:\n            left[u] = idx\n            q.append(idx)\n        idx += 1\n        if idx < n and vals[idx] != -1:\n            right[u] = idx\n            q.append(idx)\n        idx += 1\n    lvl = deque([0])\n    out = []\n    while lvl:\n        row = []\n        for _ in range(len(lvl)):\n            u = lvl.popleft()\n            row.append(str(vals[u]))\n            if left[u] != -1: lvl.append(left[u])\n            if right[u] != -1: lvl.append(right[u])\n        out.append(" ".join(row))\n    print("\\n".join(out))\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst vals = lines[1].trim().split(/\\s+/).map(Number);\nif (vals.length === 0 || vals[0] === -1) {\n  console.log(-1);\n} else {\n  const left = new Array(n).fill(-1), right = new Array(n).fill(-1);\n  const q = [0]; let qh = 0, idx = 1;\n  while (qh < q.length && idx < n) {\n    const u = q[qh++];\n    if (idx < n && vals[idx] !== -1) { left[u] = idx; q.push(idx); }\n    idx++;\n    if (idx < n && vals[idx] !== -1) { right[u] = idx; q.push(idx); }\n    idx++;\n  }\n  let curLvl = [0]; const out = [];\n  while (curLvl.length > 0) {\n    const row = [], nxt = [];\n    for (let i = 0; i < curLvl.length; i++) {\n      const u = curLvl[i];\n      row.push(vals[u]);\n      if (left[u] !== -1) nxt.push(left[u]);\n      if (right[u] !== -1) nxt.push(right[u]);\n    }\n    out.push(row.join(' '));\n    curLvl = nxt;\n  }\n  console.log(out.join('\\n'));\n}\n",
  'long long n;\ncin >> n;\nvector<long long> vals(n);\nfor (long long i = 0; i < n; i++) cin >> vals[i];\nif (n == 0 || vals[0] == -1) {\n    cout << -1 << "\\n";\n} else {\n    vector<long long> left(n, -1), right(n, -1);\n    queue<long long> q; q.push(0);\n    long long idx = 1;\n    while (!q.empty() && idx < n) {\n        long long u = q.front(); q.pop();\n        if (idx < n && vals[idx] != -1) { left[u] = idx; q.push(idx); }\n        idx++;\n        if (idx < n && vals[idx] != -1) { right[u] = idx; q.push(idx); }\n        idx++;\n    }\n    queue<long long> bfs; bfs.push(0);\n    while (!bfs.empty()) {\n        size_t sz = bfs.size();\n        for (size_t i = 0; i < sz; i++) {\n            long long u = bfs.front(); bfs.pop();\n            if (i > 0) cout << " ";\n            cout << vals[u];\n            if (left[u] != -1) bfs.push(left[u]);\n            if (right[u] != -1) bfs.push(right[u]);\n        }\n        cout << "\\n";\n    }\n}',
  explain='Level 0 is 3, level 1 is 9 20, level 2 is 15 7.',
  starters_override=override_tree()),

P('is-it-bst', 'Is It a Binary Search Tree?', 'e02-binary-trees', 109, 90, ['trees', 'dfs'],
  'Given a binary tree in compact level-order format (`-1` means no node), determine whether it is a valid **strict Binary Search Tree**: every node in a left subtree must be strictly less than its ancestor, and every node in a right subtree must be strictly greater than its ancestor.\n\nPrint `Yes` or `No`. (An empty tree is valid.)',
  'Line 1: integer `n`.\nLine 2: `n` level-order integers (`-1` for null).',
  'Print `Yes` or `No`.',
  '1 <= n <= 10^4\n0 <= node value <= 10^9 (or -1 for null)',
  [],
  [
      '7\n8 4 12 2 6 10 14',
      '7\n5 1 7 -1 -1 3 9',
      '1\n-1',
      '1\n5',
      '3\n5 5 -1',
      '7\n10 5 15 -1 12 -1 -1',
      '5\n2 1 3 -1 -1',
      _fmt_tree(_balanced_tree_arr(8000, bst=True)),
  ],
  'from collections import deque\nn = int(input())\nvals = list(map(int, input().split()))\nif not vals or vals[0] == -1:\n    print("Yes")\nelse:\n    left, right = [-1] * n, [-1] * n\n    q = deque([0])\n    idx = 1\n    while q and idx < n:\n        u = q.popleft()\n        if idx < n and vals[idx] != -1:\n            left[u] = idx\n            q.append(idx)\n        idx += 1\n        if idx < n and vals[idx] != -1:\n            right[u] = idx\n            q.append(idx)\n        idx += 1\n    st = [(0, None, None)]\n    ok = True\n    while st:\n        u, lo, hi = st.pop()\n        v = vals[u]\n        if (lo is not None and v <= lo) or (hi is not None and v >= hi):\n            ok = False\n            break\n        if right[u] != -1: st.append((right[u], v, hi))\n        if left[u] != -1: st.append((left[u], lo, v))\n    print("Yes" if ok else "No")\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst vals = lines[1].trim().split(/\\s+/).map(Number);\nif (vals.length === 0 || vals[0] === -1) {\n  console.log('Yes');\n} else {\n  const left = new Array(n).fill(-1), right = new Array(n).fill(-1);\n  const q = [0]; let qh = 0, idx = 1;\n  while (qh < q.length && idx < n) {\n    const u = q[qh++];\n    if (idx < n && vals[idx] !== -1) { left[u] = idx; q.push(idx); }\n    idx++;\n    if (idx < n && vals[idx] !== -1) { right[u] = idx; q.push(idx); }\n    idx++;\n  }\n  const st = [[0, -Infinity, Infinity]]; let ok = true;\n  while (st.length > 0) {\n    const item = st.pop(), u = item[0], lo = item[1], hi = item[2], v = vals[u];\n    if (v <= lo || v >= hi) { ok = false; break; }\n    if (right[u] !== -1) st.push([right[u], v, hi]);\n    if (left[u] !== -1) st.push([left[u], lo, v]);\n  }\n  console.log(ok ? 'Yes' : 'No');\n}\n",
  'long long n;\ncin >> n;\nvector<long long> vals(n);\nfor (long long i = 0; i < n; i++) cin >> vals[i];\nif (n == 0 || vals[0] == -1) {\n    cout << "Yes\\n";\n} else {\n    vector<long long> left(n, -1), right(n, -1);\n    queue<long long> q; q.push(0);\n    long long idx = 1;\n    while (!q.empty() && idx < n) {\n        long long u = q.front(); q.pop();\n        if (idx < n && vals[idx] != -1) { left[u] = idx; q.push(idx); }\n        idx++;\n        if (idx < n && vals[idx] != -1) { right[u] = idx; q.push(idx); }\n        idx++;\n    }\n    vector<tuple<long long, long long, long long>> st;\n    st.push_back(make_tuple(0LL, numeric_limits<long long>::min(), numeric_limits<long long>::max()));\n    bool ok = true;\n    while (!st.empty()) {\n        auto cur = st.back(); st.pop_back();\n        long long u = get<0>(cur), lo = get<1>(cur), hi = get<2>(cur), v = vals[u];\n        if (v <= lo || v >= hi) { ok = false; break; }\n        if (right[u] != -1) st.push_back(make_tuple(right[u], v, hi));\n        if (left[u] != -1) st.push_back(make_tuple(left[u], lo, v));\n    }\n    cout << (ok ? "Yes" : "No") << "\\n";\n}',
  explain='Every node satisfies strict left < node < right bounds against all ancestors.',
  starters_override=override_tree()),

P('diameter-of-a-tree', 'Diameter of a Tree', 'e02-binary-trees', 110, 90, ['trees', 'dfs'],
  'Given a binary tree in compact level-order format (`-1` means no node), compute its **diameter** — the length (measured in **number of edges**) of the longest path between any two nodes in the tree.\n\nIf the tree is empty or has a single node, print `0`.',
  'Line 1: integer `n`.\nLine 2: `n` level-order integers (`-1` for null).',
  'One integer: the diameter in edges.',
  '1 <= n <= 10^4\n0 <= node value <= 10^6 (or -1 for null)',
  [],
  [
      '5\n1 2 3 4 5',
      '1\n10',
      '1\n-1',
      '2\n1 2',
      '9\n1 2 -1 3 4 5 -1 -1 6',
      '7\n1 2 3 -1 -1 4 5',
      '11\n1 2 3 4 5 -1 -1 6 -1 -1 7',
      _fmt_tree(_balanced_tree_arr(8000)),
  ],
  'from collections import deque\nn = int(input())\nvals = list(map(int, input().split()))\nif not vals or vals[0] == -1:\n    print(0)\nelse:\n    left, right = [-1] * n, [-1] * n\n    q = deque([0])\n    idx = 1\n    while q and idx < n:\n        u = q.popleft()\n        if idx < n and vals[idx] != -1:\n            left[u] = idx\n            q.append(idx)\n        idx += 1\n        if idx < n and vals[idx] != -1:\n            right[u] = idx\n            q.append(idx)\n        idx += 1\n    order = []\n    st = [0]\n    while st:\n        u = st.pop()\n        order.append(u)\n        if left[u] != -1: st.append(left[u])\n        if right[u] != -1: st.append(right[u])\n    h = [0] * n\n    diam = 0\n    for u in reversed(order):\n        lh = h[left[u]] if left[u] != -1 else 0\n        rh = h[right[u]] if right[u] != -1 else 0\n        if lh + rh > diam:\n            diam = lh + rh\n        h[u] = 1 + (lh if lh > rh else rh)\n    print(diam)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst vals = lines[1].trim().split(/\\s+/).map(Number);\nif (vals.length === 0 || vals[0] === -1) {\n  console.log(0);\n} else {\n  const left = new Array(n).fill(-1), right = new Array(n).fill(-1);\n  const q = [0]; let qh = 0, idx = 1;\n  while (qh < q.length && idx < n) {\n    const u = q[qh++];\n    if (idx < n && vals[idx] !== -1) { left[u] = idx; q.push(idx); }\n    idx++;\n    if (idx < n && vals[idx] !== -1) { right[u] = idx; q.push(idx); }\n    idx++;\n  }\n  const order = [], st = [0];\n  while (st.length > 0) {\n    const u = st.pop(); order.push(u);\n    if (left[u] !== -1) st.push(left[u]);\n    if (right[u] !== -1) st.push(right[u]);\n  }\n  const h = new Array(n).fill(0); let diam = 0;\n  for (let i = order.length - 1; i >= 0; i--) {\n    const u = order[i];\n    const lh = left[u] !== -1 ? h[left[u]] : 0;\n    const rh = right[u] !== -1 ? h[right[u]] : 0;\n    if (lh + rh > diam) diam = lh + rh;\n    h[u] = 1 + (lh > rh ? lh : rh);\n  }\n  console.log(diam);\n}\n",
  'long long n;\ncin >> n;\nvector<long long> vals(n);\nfor (long long i = 0; i < n; i++) cin >> vals[i];\nif (n == 0 || vals[0] == -1) {\n    cout << 0 << "\\n";\n} else {\n    vector<long long> left(n, -1), right(n, -1);\n    queue<long long> q; q.push(0);\n    long long idx = 1;\n    while (!q.empty() && idx < n) {\n        long long u = q.front(); q.pop();\n        if (idx < n && vals[idx] != -1) { left[u] = idx; q.push(idx); }\n        idx++;\n        if (idx < n && vals[idx] != -1) { right[u] = idx; q.push(idx); }\n        idx++;\n    }\n    vector<long long> order, st; st.push_back(0);\n    while (!st.empty()) {\n        long long u = st.back(); st.pop_back(); order.push_back(u);\n        if (left[u] != -1) st.push_back(left[u]);\n        if (right[u] != -1) st.push_back(right[u]);\n    }\n    vector<long long> h(n, 0); long long diam = 0;\n    for (long long i = (long long)order.size() - 1; i >= 0; i--) {\n        long long u = order[i];\n        long long lh = (left[u] != -1) ? h[left[u]] : 0;\n        long long rh = (right[u] != -1) ? h[right[u]] : 0;\n        diam = max(diam, lh + rh);\n        h[u] = 1 + max(lh, rh);\n    }\n    cout << diam << "\\n";\n}',
  explain='Path 4 -> 2 -> 1 -> 3 (or 5 -> 2 -> 1 -> 3) has 3 edges.',
  starters_override=override_tree()),

# ---------------------------------------------------------------- E3: graph traversal (100 XP)
P('connected-components', 'Connected Components', 'e03-graph-traversal', 111, 100, ['graphs', 'bfs', 'dfs'],
  'Given an undirected graph with `n` vertices (`1` to `n`) and `m` edges, count how many **connected components** exist. Isolated vertices with no edges count as individual components.',
  'Line 1: two integers `n` and `m`.\nNext `m` lines: two integers `u` and `v` representing an undirected edge.',
  'One integer: the number of connected components.',
  '1 <= n <= 10^4\n0 <= m <= 2 * 10^4',
  [],
  [
      '5 3\n1 2\n2 3\n4 5',
      '4 0',
      '1 0',
      '5 4\n1 2\n2 3\n3 4\n4 5',
      '6 4\n1 2\n2 1\n3 4\n3 4',
      '5 5\n1 2\n2 3\n3 1\n4 5\n5 4',
      '7 3\n1 7\n2 6\n3 5',
      _make_undirected_graph(6000, 8000),
  ],
  'import sys\nfrom collections import deque\ndata = list(map(int, sys.stdin.buffer.read().split()))\nn, m = data[0], data[1]\nadj = [[] for _ in range(n + 1)]\nidx = 2\nfor _ in range(m):\n    u, v = data[idx], data[idx + 1]\n    idx += 2\n    adj[u].append(v)\n    adj[v].append(u)\nvis = [False] * (n + 1)\ncomps = 0\nfor s in range(1, n + 1):\n    if not vis[s]:\n        comps += 1\n        vis[s] = True\n        q = deque([s])\n        while q:\n            u = q.popleft()\n            for v in adj[u]:\n                if not vis[v]:\n                    vis[v] = True\n                    q.append(v)\nprint(comps)\n',
  "const tokens = require('fs').readFileSync('/dev/stdin', 'utf8').trim().split(/\\s+/);\nlet p = 0;\nconst n = Number(tokens[p++]), m = Number(tokens[p++]);\nconst adj = Array.from({length: n + 1}, function() { return []; });\nfor (let i = 0; i < m; i++) {\n  const u = Number(tokens[p++]), v = Number(tokens[p++]);\n  adj[u].push(v); adj[v].push(u);\n}\nconst vis = new Uint8Array(n + 1);\nlet comps = 0;\nfor (let s = 1; s <= n; s++) {\n  if (!vis[s]) {\n    comps++; vis[s] = 1;\n    const q = [s]; let qh = 0;\n    while (qh < q.length) {\n      const u = q[qh++];\n      const nb = adj[u];\n      for (let i = 0; i < nb.length; i++) {\n        if (!vis[nb[i]]) { vis[nb[i]] = 1; q.push(nb[i]); }\n      }\n    }\n  }\n}\nconsole.log(comps);\n",
  'long long n, m;\ncin >> n >> m;\nvector<vector<long long>> adj(n + 1);\nfor (long long i = 0; i < m; i++) {\n    long long u, v; cin >> u >> v;\n    adj[u].push_back(v); adj[v].push_back(u);\n}\nvector<char> vis(n + 1, 0);\nlong long comps = 0;\nfor (long long s = 1; s <= n; s++) {\n    if (!vis[s]) {\n        comps++; vis[s] = 1;\n        queue<long long> q; q.push(s);\n        while (!q.empty()) {\n            long long u = q.front(); q.pop();\n            for (long long v : adj[u]) {\n                if (!vis[v]) { vis[v] = 1; q.push(v); }\n            }\n        }\n    }\n}\ncout << comps << "\\n";',
  explain='Vertices {1,2,3} form one component and {4,5} form a second -> 2 components.',
  starters_override=override_edges(False)),

P('number-of-islands', 'Number of Islands', 'e03-graph-traversal', 112, 100, ['graphs', 'bfs', 'matrices'],
  'Given an `r x c` grid of `0`s (water) and `1`s (land), count how many **islands** exist. Two `1` cells belong to the same island if they share a horizontal or vertical edge.',
  'Line 1: two integers `r` and `c`.\nNext `r` lines: `c` integers (`0` or `1`).',
  'One integer: the number of islands.',
  '1 <= r, c <= 120',
  [],
  [
      '4 5\n1 1 0 0 0\n1 1 0 0 0\n0 0 1 0 0\n0 0 0 1 1',
      '3 3\n0 0 0\n0 0 0\n0 0 0',
      '1 1\n1',
      '1 1\n0',
      '3 3\n1 0 1\n0 1 0\n1 0 1',
      '2 5\n1 1 1 1 1\n1 1 1 1 1',
      '4 4\n1 1 1 1\n1 0 0 1\n1 0 0 1\n1 1 1 1',
      _make_islands_grid(90, 90, 0.45),
  ],
  'from collections import deque\nr, c = map(int, input().split())\ngrid = [list(map(int, input().split())) for _ in range(r)]\nislands = 0\nfor i in range(r):\n    for j in range(c):\n        if grid[i][j] == 1:\n            islands += 1\n            grid[i][j] = 0\n            q = deque([(i, j)])\n            while q:\n                x, y = q.popleft()\n                for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):\n                    if 0 <= nx < r and 0 <= ny < c and grid[nx][ny] == 1:\n                        grid[nx][ny] = 0\n                        q.append((nx, ny))\nprint(islands)\n',
  JS_IN + "const [r, c] = lines[0].trim().split(/\\s+/).map(Number);\nconst grid = lines.slice(1, 1 + r).map(function(l) { return l.trim().split(/\\s+/).map(Number); });\nlet islands = 0;\nconst dr = [1, -1, 0, 0], dc = [0, 0, 1, -1];\nfor (let i = 0; i < r; i++) {\n  for (let j = 0; j < c; j++) {\n    if (grid[i][j] === 1) {\n      islands++; grid[i][j] = 0;\n      const q = [i * c + j]; let qh = 0;\n      while (qh < q.length) {\n        const code = q[qh++], x = Math.floor(code / c), y = code % c;\n        for (let d = 0; d < 4; d++) {\n          const nx = x + dr[d], ny = y + dc[d];\n          if (nx >= 0 && nx < r && ny >= 0 && ny < c && grid[nx][ny] === 1) {\n            grid[nx][ny] = 0; q.push(nx * c + ny);\n          }\n        }\n      }\n    }\n  }\n}\nconsole.log(islands);\n",
  'long long r, c;\ncin >> r >> c;\nvector<vector<int>> grid(r, vector<int>(c));\nfor (long long i = 0; i < r; i++)\n    for (long long j = 0; j < c; j++) cin >> grid[i][j];\nlong long islands = 0;\nint dr[4] = {1, -1, 0, 0}, dc[4] = {0, 0, 1, -1};\nfor (long long i = 0; i < r; i++) {\n    for (long long j = 0; j < c; j++) {\n        if (grid[i][j] == 1) {\n            islands++; grid[i][j] = 0;\n            queue<pair<long long, long long>> q; q.push({i, j});\n            while (!q.empty()) {\n                auto cur = q.front(); q.pop();\n                for (int d = 0; d < 4; d++) {\n                    long long nx = cur.first + dr[d], ny = cur.second + dc[d];\n                    if (nx >= 0 && nx < r && ny >= 0 && ny < c && grid[nx][ny] == 1) {\n                        grid[nx][ny] = 0; q.push({nx, ny});\n                    }\n                }\n            }\n        }\n    }\n}\ncout << islands << "\\n";',
  explain='There are 3 separate 4-connected land groups.',
  starters_override=override_grid()),

P('shortest-path-unweighted', 'Shortest Path in an Unweighted Graph', 'e03-graph-traversal', 113, 100, ['graphs', 'bfs'],
  'Given an undirected unweighted graph with `n` vertices (`1..n`), `m` edges, a source `s`, and a destination `t`, find the minimum number of edges needed to walk from `s` to `t`. Print `-1` if `t` cannot be reached from `s`.',
  'Line 1: four integers `n`, `m`, `s`, `t`.\nNext `m` lines: two integers `u` and `v`.',
  'One integer: the shortest distance in edges, or `-1`.',
  '1 <= n <= 10^4\n0 <= m <= 2 * 10^4\n1 <= s, t <= n',
  [],
  [
      '5 5 1 5\n1 2\n1 3\n2 4\n3 5\n4 5',
      '4 2 1 4\n1 2\n3 4',
      '3 0 2 2',
      '3 0 1 2',
      '4 4 1 3\n1 2\n2 3\n1 4\n4 3',
      '6 6 1 6\n1 2\n2 3\n3 4\n4 5\n5 6\n1 4',
      '5 4 2 5\n1 2\n2 3\n3 4\n4 5',
      f'6000 8000 1 5999\n' + '\n'.join(_make_undirected_graph(6000, 8000).splitlines()[1:]),
  ],
  'import sys\nfrom collections import deque\ndata = list(map(int, sys.stdin.buffer.read().split()))\nn, m, s, t = data[0], data[1], data[2], data[3]\nadj = [[] for _ in range(n + 1)]\nidx = 4\nfor _ in range(m):\n    u, v = data[idx], data[idx + 1]\n    idx += 2\n    adj[u].append(v)\n    adj[v].append(u)\ndist = [-1] * (n + 1)\ndist[s] = 0\nq = deque([s])\nwhile q:\n    u = q.popleft()\n    if u == t:\n        break\n    for v in adj[u]:\n        if dist[v] == -1:\n            dist[v] = dist[u] + 1\n            q.append(v)\nprint(dist[t])\n',
  "const tokens = require('fs').readFileSync('/dev/stdin', 'utf8').trim().split(/\\s+/);\nlet p = 0;\nconst n = Number(tokens[p++]), m = Number(tokens[p++]), s = Number(tokens[p++]), t = Number(tokens[p++]);\nconst adj = Array.from({length: n + 1}, function() { return []; });\nfor (let i = 0; i < m; i++) {\n  const u = Number(tokens[p++]), v = Number(tokens[p++]);\n  adj[u].push(v); adj[v].push(u);\n}\nconst dist = new Array(n + 1).fill(-1);\ndist[s] = 0;\nconst q = [s]; let qh = 0;\nwhile (qh < q.length) {\n  const u = q[qh++];\n  if (u === t) break;\n  const nb = adj[u];\n  for (let i = 0; i < nb.length; i++) {\n    if (dist[nb[i]] === -1) { dist[nb[i]] = dist[u] + 1; q.push(nb[i]); }\n  }\n}\nconsole.log(dist[t]);\n",
  'long long n, m, s, t;\ncin >> n >> m >> s >> t;\nvector<vector<long long>> adj(n + 1);\nfor (long long i = 0; i < m; i++) {\n    long long u, v; cin >> u >> v;\n    adj[u].push_back(v); adj[v].push_back(u);\n}\nvector<long long> dist(n + 1, -1);\ndist[s] = 0;\nqueue<long long> q; q.push(s);\nwhile (!q.empty()) {\n    long long u = q.front(); q.pop();\n    if (u == t) break;\n    for (long long v : adj[u]) {\n        if (dist[v] == -1) { dist[v] = dist[u] + 1; q.push(v); }\n    }\n}\ncout << dist[t] << "\\n";',
  explain='1 -> 3 -> 5 takes 2 edges.',
  starters_override=override_edges(False, ('s', 't'))),

P('detect-cycle-undirected', 'Detect a Cycle in an Undirected Graph', 'e03-graph-traversal', 114, 100, ['graphs', 'dfs', 'bfs'],
  'Given a simple undirected graph with `n` vertices (`1..n`) and `m` edges, determine whether the graph contains **at least one cycle** across any connected component.\n\nPrint `Yes` or `No`.',
  'Line 1: two integers `n` and `m`.\nNext `m` lines: two integers `u` and `v`.',
  'Print `Yes` or `No`.',
  '1 <= n <= 10^4\n0 <= m <= 2 * 10^4',
  [],
  [
      '4 4\n1 2\n2 3\n3 4\n4 2',
      '4 3\n1 2\n2 3\n3 4',
      '5 0',
      '6 4\n1 2\n2 3\n4 5\n5 6',
      '6 5\n1 2\n4 5\n5 6\n6 4\n2 3',
      '3 3\n1 2\n2 3\n3 1',
      '5000 4999\n' + '\n'.join(f'{i} {i + 1}' for i in range(1, 5000)),
      _make_undirected_graph(5000, 6000),
  ],
  'import sys\nfrom collections import deque\ndata = list(map(int, sys.stdin.buffer.read().split()))\nn, m = data[0], data[1]\nadj = [[] for _ in range(n + 1)]\nidx = 2\nfor _ in range(m):\n    u, v = data[idx], data[idx + 1]\n    idx += 2\n    adj[u].append(v)\n    adj[v].append(u)\nvis = [False] * (n + 1)\nhas_cycle = False\nfor s in range(1, n + 1):\n    if not vis[s]:\n        vis[s] = True\n        q = deque([(s, 0)])\n        while q and not has_cycle:\n            u, par = q.popleft()\n            for v in adj[u]:\n                if not vis[v]:\n                    vis[v] = True\n                    q.append((v, u))\n                elif v != par:\n                    has_cycle = True\n                    break\nprint("Yes" if has_cycle else "No")\n',
  "const tokens = require('fs').readFileSync('/dev/stdin', 'utf8').trim().split(/\\s+/);\nlet p = 0;\nconst n = Number(tokens[p++]), m = Number(tokens[p++]);\nconst adj = Array.from({length: n + 1}, function() { return []; });\nfor (let i = 0; i < m; i++) {\n  const u = Number(tokens[p++]), v = Number(tokens[p++]);\n  adj[u].push(v); adj[v].push(u);\n}\nconst vis = new Uint8Array(n + 1);\nlet cycle = false;\nfor (let s = 1; s <= n && !cycle; s++) {\n  if (!vis[s]) {\n    vis[s] = 1;\n    const q = [[s, 0]]; let qh = 0;\n    while (qh < q.length && !cycle) {\n      const cur = q[qh++], u = cur[0], par = cur[1], nb = adj[u];\n      for (let i = 0; i < nb.length; i++) {\n        const v = nb[i];\n        if (!vis[v]) { vis[v] = 1; q.push([v, u]); }\n        else if (v !== par) { cycle = true; break; }\n      }\n    }\n  }\n}\nconsole.log(cycle ? 'Yes' : 'No');\n",
  'long long n, m;\ncin >> n >> m;\nvector<vector<long long>> adj(n + 1);\nfor (long long i = 0; i < m; i++) {\n    long long u, v; cin >> u >> v;\n    adj[u].push_back(v); adj[v].push_back(u);\n}\nvector<char> vis(n + 1, 0);\nbool cycle = false;\nfor (long long s = 1; s <= n && !cycle; s++) {\n    if (!vis[s]) {\n        vis[s] = 1;\n        queue<pair<long long, long long>> q; q.push({s, 0});\n        while (!q.empty() && !cycle) {\n            auto cur = q.front(); q.pop();\n            long long u = cur.first, par = cur.second;\n            for (long long v : adj[u]) {\n                if (!vis[v]) { vis[v] = 1; q.push({v, u}); }\n                else if (v != par) { cycle = true; break; }\n            }\n        }\n    }\n}\ncout << (cycle ? "Yes" : "No") << "\\n";',
  explain='Vertices 2-3-4-2 form a cycle.',
  starters_override=override_edges(False)),

P('bipartite-check', 'Bipartite Check', 'e03-graph-traversal', 115, 100, ['graphs', 'bfs'],
  'An undirected graph is **bipartite** if its vertices can be colored with two colors such that every edge connects vertices of different colors. Given `n` vertices and `m` edges, print `Yes` if the graph is bipartite, otherwise `No`.',
  'Line 1: two integers `n` and `m`.\nNext `m` lines: two integers `u` and `v`.',
  'Print `Yes` or `No`.',
  '1 <= n <= 10^4\n0 <= m <= 2 * 10^4',
  [],
  [
      '4 4\n1 2\n2 3\n3 4\n4 1',
      '3 3\n1 2\n2 3\n3 1',
      '4 0',
      '6 5\n1 2\n3 4\n4 5\n5 3\n5 6',
      '1 0',
      '2 1\n1 2',
      '5 4\n1 2\n2 3\n3 4\n4 5',
      _make_bipartite_graph(5000, 8000),
  ],
  'import sys\nfrom collections import deque\ndata = list(map(int, sys.stdin.buffer.read().split()))\nn, m = data[0], data[1]\nadj = [[] for _ in range(n + 1)]\nidx = 2\nfor _ in range(m):\n    u, v = data[idx], data[idx + 1]\n    idx += 2\n    adj[u].append(v)\n    adj[v].append(u)\ncolor = [-1] * (n + 1)\nbip = True\nfor s in range(1, n + 1):\n    if color[s] == -1:\n        color[s] = 0\n        q = deque([s])\n        while q and bip:\n            u = q.popleft()\n            for v in adj[u]:\n                if color[v] == -1:\n                    color[v] = 1 - color[u]\n                    q.append(v)\n                elif color[v] == color[u]:\n                    bip = False\n                    break\nprint("Yes" if bip else "No")\n',
  "const tokens = require('fs').readFileSync('/dev/stdin', 'utf8').trim().split(/\\s+/);\nlet p = 0;\nconst n = Number(tokens[p++]), m = Number(tokens[p++]);\nconst adj = Array.from({length: n + 1}, function() { return []; });\nfor (let i = 0; i < m; i++) {\n  const u = Number(tokens[p++]), v = Number(tokens[p++]);\n  adj[u].push(v); adj[v].push(u);\n}\nconst color = new Array(n + 1).fill(-1);\nlet bip = true;\nfor (let s = 1; s <= n && bip; s++) {\n  if (color[s] === -1) {\n    color[s] = 0;\n    const q = [s]; let qh = 0;\n    while (qh < q.length && bip) {\n      const u = q[qh++], nb = adj[u];\n      for (let i = 0; i < nb.length; i++) {\n        const v = nb[i];\n        if (color[v] === -1) { color[v] = 1 - color[u]; q.push(v); }\n        else if (color[v] === color[u]) { bip = false; break; }\n      }\n    }\n  }\n}\nconsole.log(bip ? 'Yes' : 'No');\n",
  'long long n, m;\ncin >> n >> m;\nvector<vector<long long>> adj(n + 1);\nfor (long long i = 0; i < m; i++) {\n    long long u, v; cin >> u >> v;\n    adj[u].push_back(v); adj[v].push_back(u);\n}\nvector<int> color(n + 1, -1);\nbool bip = true;\nfor (long long s = 1; s <= n && bip; s++) {\n    if (color[s] == -1) {\n        color[s] = 0;\n        queue<long long> q; q.push(s);\n        while (!q.empty() && bip) {\n            long long u = q.front(); q.pop();\n            for (long long v : adj[u]) {\n                if (color[v] == -1) { color[v] = 1 - color[u]; q.push(v); }\n                else if (color[v] == color[u]) { bip = false; break; }\n            }\n        }\n    }\n}\ncout << (bip ? "Yes" : "No") << "\\n";',
  explain='A 4-cycle can be 2-colored as {1,3} and {2,4}.',
  starters_override=override_edges(False)),

# ---------------------------------------------------------------- E4: shortest paths and ordering (110 XP)
P('dijkstra-shortest-path', 'Dijkstra Shortest Path', 'e04-shortest-paths-and-ordering', 116, 110, ['graphs', 'shortest-path', 'heap'],
  'Given a **directed weighted** graph with `n` vertices (`1..n`) and `m` edges with positive weights `w`, compute the shortest path distance from vertex `1` to every vertex `1, 2, ..., n`. Print `-1` for unreachable vertices.',
  'Line 1: two integers `n` and `m`.\nNext `m` lines: three integers `u`, `v`, `w` representing a directed edge `u -> v` with weight `w`.',
  'One line with `n` space-separated distances from vertex `1`.',
  '1 <= n <= 5000\n0 <= m <= 15000\n1 <= w <= 10^6',
  [],
  [
      '4 5\n1 2 4\n1 3 1\n3 2 2\n2 4 1\n3 4 6',
      '4 2\n1 2 5\n3 4 2',
      '1 0',
      '3 3\n1 2 10\n1 2 3\n2 3 4',
      '5 4\n1 2 1\n2 3 2\n3 4 3\n4 5 4',
      '3 2\n2 3 1\n3 1 1',
      '4 4\n1 2 100\n1 3 1\n3 2 2\n2 4 50',
      _make_weighted_graph(4000, 10000, directed=True),
  ],
  'import sys, heapq\ndata = list(map(int, sys.stdin.buffer.read().split()))\nn, m = data[0], data[1]\nadj = [[] for _ in range(n + 1)]\nidx = 2\nfor _ in range(m):\n    u, v, w = data[idx], data[idx + 1], data[idx + 2]\n    idx += 3\n    adj[u].append((v, w))\nINF = 10**15\ndist = [INF] * (n + 1)\ndist[1] = 0\npq = [(0, 1)]\nwhile pq:\n    d, u = heapq.heappop(pq)\n    if d > dist[u]:\n        continue\n    for v, w in adj[u]:\n        nd = d + w\n        if nd < dist[v]:\n            dist[v] = nd\n            heapq.heappush(pq, (nd, v))\nprint(" ".join(str(-1 if dist[i] == INF else dist[i]) for i in range(1, n + 1)))\n',
  "const tokens = require('fs').readFileSync('/dev/stdin', 'utf8').trim().split(/\\s+/);\nlet p = 0;\nconst n = Number(tokens[p++]), m = Number(tokens[p++]);\nconst adj = Array.from({length: n + 1}, function() { return []; });\nfor (let i = 0; i < m; i++) {\n  const u = Number(tokens[p++]), v = Number(tokens[p++]), w = Number(tokens[p++]);\n  adj[u].push([v, w]);\n}\nconst INF = 1e15;\nconst dist = new Array(n + 1).fill(INF);\ndist[1] = 0;\nconst heap = [[0, 1]];\nfunction push(item) {\n  heap.push(item);\n  let i = heap.length - 1;\n  while (i > 0) {\n    const par = (i - 1) >> 1;\n    if (heap[par][0] <= heap[i][0]) break;\n    const t = heap[par]; heap[par] = heap[i]; heap[i] = t;\n    i = par;\n  }\n}\nfunction pop() {\n  const top = heap[0], last = heap.pop();\n  if (heap.length > 0) {\n    heap[0] = last;\n    let i = 0, len = heap.length;\n    while (true) {\n      let l = 2 * i + 1, r = 2 * i + 2, s = i;\n      if (l < len && heap[l][0] < heap[s][0]) s = l;\n      if (r < len && heap[r][0] < heap[s][0]) s = r;\n      if (s === i) break;\n      const t = heap[i]; heap[i] = heap[s]; heap[s] = t;\n      i = s;\n    }\n  }\n  return top;\n}\nwhile (heap.length > 0) {\n  const top = pop(), d = top[0], u = top[1];\n  if (d > dist[u]) continue;\n  const nb = adj[u];\n  for (let i = 0; i < nb.length; i++) {\n    const v = nb[i][0], w = nb[i][1], nd = d + w;\n    if (nd < dist[v]) { dist[v] = nd; push([nd, v]); }\n  }\n}\nconst out = [];\nfor (let i = 1; i <= n; i++) out.push(dist[i] === INF ? -1 : dist[i]);\nconsole.log(out.join(' '));\n",
  'long long n, m;\ncin >> n >> m;\nvector<vector<pair<long long, long long>>> adj(n + 1);\nfor (long long i = 0; i < m; i++) {\n    long long u, v, w; cin >> u >> v >> w;\n    adj[u].push_back({v, w});\n}\nconst long long INF = 1000000000000000LL;\nvector<long long> dist(n + 1, INF);\ndist[1] = 0;\npriority_queue<pair<long long, long long>, vector<pair<long long, long long>>, greater<pair<long long, long long>>> pq;\npq.push({0, 1});\nwhile (!pq.empty()) {\n    auto cur = pq.top(); pq.pop();\n    long long d = cur.first, u = cur.second;\n    if (d > dist[u]) continue;\n    for (const auto& e : adj[u]) {\n        if (d + e.second < dist[e.first]) {\n            dist[e.first] = d + e.second;\n            pq.push({dist[e.first], e.first});\n        }\n    }\n}\nfor (long long i = 1; i <= n; i++) {\n    if (i > 1) cout << " ";\n    cout << (dist[i] == INF ? -1 : dist[i]);\n}\ncout << "\\n";',
  explain='From 1: dist[1]=0, dist[3]=1, dist[2]=1+2=3, dist[4]=3+1=4.',
  starters_override=override_edges(True)),

P('lex-smallest-topo-order', 'Lexicographically Smallest Topological Order', 'e04-shortest-paths-and-ordering', 117, 110, ['graphs', 'topological-sort', 'heap'],
  'Given a directed graph with `n` vertices (`1..n`) and `m` edges `u -> v` (`u` must appear before `v`), print the **lexicographically smallest** valid topological ordering using space-separated vertex numbers. If the graph has a cycle (no topological order exists), print `-1`.',
  'Line 1: two integers `n` and `m`.\nNext `m` lines: directed edges `u v`.',
  'The lexicographically smallest ordering of `1..n`, or `-1`.',
  '1 <= n <= 5000\n0 <= m <= 15000',
  [],
  [
      '4 3\n2 4\n3 1\n1 4',
      '3 3\n1 2\n2 3\n3 1',
      '4 0',
      '1 0',
      '5 4\n5 4\n4 3\n3 2\n2 1',
      '5 3\n1 3\n2 3\n3 5',
      '4 4\n1 2\n3 4\n2 1\n4 3',
      _make_large_dag(4000, 8000),
  ],
  'import sys, heapq\ndata = list(map(int, sys.stdin.buffer.read().split()))\nn, m = data[0], data[1]\nadj = [[] for _ in range(n + 1)]\nindeg = [0] * (n + 1)\nidx = 2\nfor _ in range(m):\n    u, v = data[idx], data[idx + 1]\n    idx += 2\n    adj[u].append(v)\n    indeg[v] += 1\npq = [i for i in range(1, n + 1) if indeg[i] == 0]\nheapq.heapify(pq)\norder = []\nwhile pq:\n    u = heapq.heappop(pq)\n    order.append(u)\n    for v in adj[u]:\n        indeg[v] -= 1\n        if indeg[v] == 0:\n            heapq.heappush(pq, v)\nprint(" ".join(map(str, order)) if len(order) == n else -1)\n',
  "const tokens = require('fs').readFileSync('/dev/stdin', 'utf8').trim().split(/\\s+/);\nlet p = 0;\nconst n = Number(tokens[p++]), m = Number(tokens[p++]);\nconst adj = Array.from({length: n + 1}, function() { return []; });\nconst indeg = new Array(n + 1).fill(0);\nfor (let i = 0; i < m; i++) {\n  const u = Number(tokens[p++]), v = Number(tokens[p++]);\n  adj[u].push(v); indeg[v]++;\n}\nconst heap = [];\nfunction push(x) {\n  heap.push(x);\n  let i = heap.length - 1;\n  while (i > 0) {\n    const par = (i - 1) >> 1;\n    if (heap[par] <= heap[i]) break;\n    const t = heap[par]; heap[par] = heap[i]; heap[i] = t;\n    i = par;\n  }\n}\nfunction pop() {\n  const top = heap[0], last = heap.pop();\n  if (heap.length > 0) {\n    heap[0] = last;\n    let i = 0, len = heap.length;\n    while (true) {\n      let l = 2 * i + 1, r = 2 * i + 2, s = i;\n      if (l < len && heap[l] < heap[s]) s = l;\n      if (r < len && heap[r] < heap[s]) s = r;\n      if (s === i) break;\n      const t = heap[i]; heap[i] = heap[s]; heap[s] = t;\n      i = s;\n    }\n  }\n  return top;\n}\nfor (let i = 1; i <= n; i++) if (indeg[i] === 0) push(i);\nconst order = [];\nwhile (heap.length > 0) {\n  const u = pop(); order.push(u);\n  const nb = adj[u];\n  for (let i = 0; i < nb.length; i++) {\n    if (--indeg[nb[i]] === 0) push(nb[i]);\n  }\n}\nconsole.log(order.length === n ? order.join(' ') : -1);\n",
  'long long n, m;\ncin >> n >> m;\nvector<vector<long long>> adj(n + 1);\nvector<long long> indeg(n + 1, 0);\nfor (long long i = 0; i < m; i++) {\n    long long u, v; cin >> u >> v;\n    adj[u].push_back(v); indeg[v]++;\n}\npriority_queue<long long, vector<long long>, greater<long long>> pq;\nfor (long long i = 1; i <= n; i++) if (indeg[i] == 0) pq.push(i);\nvector<long long> order;\nwhile (!pq.empty()) {\n    long long u = pq.top(); pq.pop(); order.push_back(u);\n    for (long long v : adj[u]) if (--indeg[v] == 0) pq.push(v);\n}\nif ((long long)order.size() != n) {\n    cout << -1 << "\\n";\n} else {\n    for (size_t i = 0; i < order.size(); i++) {\n        if (i > 0) cout << " ";\n        cout << order[i];\n    }\n    cout << "\\n";\n}',
  explain='Available nodes with in-degree 0 initially are {2, 3}. Pick 2 first, then 3 unlocks 1, then 1 unlocks 4 -> 2 3 1 4.',
  starters_override=override_edges(False)),

P('course-schedule', 'Course Schedule', 'e04-shortest-paths-and-ordering', 118, 110, ['graphs', 'topological-sort'],
  'There are `n` courses labeled `1` to `n` and `m` prerequisite constraints `a b` meaning you must complete course `b` before taking course `a`.\n\nPrint `Yes` if it is possible to finish all `n` courses, or `No` if a circular dependency makes completion impossible.',
  'Line 1: two integers `n` and `m`.\nNext `m` lines: two integers `a` and `b` (`b` prerequisite for `a`).',
  'Print `Yes` or `No`.',
  '1 <= n <= 10^4\n0 <= m <= 2 * 10^4',
  [],
  [
      '4 3\n2 1\n3 2\n4 3',
      '2 2\n1 2\n2 1',
      '5 0',
      '1 0',
      '4 4\n2 1\n3 2\n4 3\n2 4',
      '5 4\n2 1\n3 1\n4 2\n5 3',
      '2 1\n1 1',
      _make_large_dag(5000, 10000),
  ],
  'import sys\nfrom collections import deque\ndata = list(map(int, sys.stdin.buffer.read().split()))\nn, m = data[0], data[1]\nadj = [[] for _ in range(n + 1)]\nindeg = [0] * (n + 1)\nidx = 2\nfor _ in range(m):\n    a, b = data[idx], data[idx + 1]\n    idx += 2\n    adj[b].append(a)\n    indeg[a] += 1\nq = deque(i for i in range(1, n + 1) if indeg[i] == 0)\ntaken = 0\nwhile q:\n    u = q.popleft()\n    taken += 1\n    for v in adj[u]:\n        indeg[v] -= 1\n        if indeg[v] == 0:\n            q.append(v)\nprint("Yes" if taken == n else "No")\n',
  "const tokens = require('fs').readFileSync('/dev/stdin', 'utf8').trim().split(/\\s+/);\nlet p = 0;\nconst n = Number(tokens[p++]), m = Number(tokens[p++]);\nconst adj = Array.from({length: n + 1}, function() { return []; });\nconst indeg = new Array(n + 1).fill(0);\nfor (let i = 0; i < m; i++) {\n  const a = Number(tokens[p++]), b = Number(tokens[p++]);\n  adj[b].push(a); indeg[a]++;\n}\nconst q = []; let qh = 0, taken = 0;\nfor (let i = 1; i <= n; i++) if (indeg[i] === 0) q.push(i);\nwhile (qh < q.length) {\n  const u = q[qh++]; taken++;\n  const nb = adj[u];\n  for (let i = 0; i < nb.length; i++) {\n    if (--indeg[nb[i]] === 0) q.push(nb[i]);\n  }\n}\nconsole.log(taken === n ? 'Yes' : 'No');\n",
  'long long n, m;\ncin >> n >> m;\nvector<vector<long long>> adj(n + 1);\nvector<long long> indeg(n + 1, 0);\nfor (long long i = 0; i < m; i++) {\n    long long a, b; cin >> a >> b;\n    adj[b].push_back(a); indeg[a]++;\n}\nqueue<long long> q;\nfor (long long i = 1; i <= n; i++) if (indeg[i] == 0) q.push(i);\nlong long taken = 0;\nwhile (!q.empty()) {\n    long long u = q.front(); q.pop(); taken++;\n    for (long long v : adj[u]) if (--indeg[v] == 0) q.push(v);\n}\ncout << (taken == n ? "Yes" : "No") << "\\n";',
  explain='You can take courses in order 1 -> 2 -> 3 -> 4.',
  starters_override=override_edges(False)),

P('cheapest-flight-k-stops', 'Cheapest Flight Within K Stops', 'e04-shortest-paths-and-ordering', 119, 110, ['graphs', 'shortest-path', 'dp'],
  'Given `n` cities (`1..n`), `m` directed flights `(u, v, w)`, starting city `src`, destination `dst`, and maximum intermediate stops `k` (`k` stops means at most `k + 1` flight segments), find the **cheapest cost** from `src` to `dst` using at most `k` stops, or print `-1` if no valid route exists.',
  'Line 1: five integers `n`, `m`, `src`, `dst`, `k`.\nNext `m` lines: three integers `u`, `v`, `w`.',
  'One integer: the minimum cost, or `-1`.',
  '1 <= n <= 1000\n0 <= m <= 4000\n0 <= k < n\n1 <= w <= 10^5',
  [],
  [
      '4 5 1 4 1\n1 2 100\n2 3 100\n3 1 100\n2 4 600\n3 4 200',
      '4 5 1 4 0\n1 2 100\n2 3 100\n1 4 800\n2 4 200\n3 4 100',
      '3 2 1 3 0\n1 2 50\n2 3 50',
      '3 1 2 2 0\n1 2 10',
      '4 4 1 4 2\n1 2 10\n2 3 10\n3 4 10\n1 4 100',
      '3 3 1 3 1\n1 2 100\n2 3 100\n1 3 500',
      '4 3 1 4 1\n1 2 5\n2 3 5\n3 4 5',
      f'500 2000 1 500 30\n' + '\n'.join(_make_weighted_graph(500, 2000, directed=True, max_w=1000).splitlines()[1:]),
  ],
  'import sys\ndata = list(map(int, sys.stdin.buffer.read().split()))\nn, m, src, dst, k = data[0], data[1], data[2], data[3], data[4]\nedges = []\nidx = 5\nfor _ in range(m):\n    edges.append((data[idx], data[idx + 1], data[idx + 2]))\n    idx += 3\nINF = 10**15\ndist = [INF] * (n + 1)\ndist[src] = 0\nfor _ in range(k + 1):\n    nxt = dist[:]\n    for u, v, w in edges:\n        if dist[u] + w < nxt[v]:\n            nxt[v] = dist[u] + w\n    dist = nxt\nprint(-1 if dist[dst] >= INF else dist[dst])\n',
  "const tokens = require('fs').readFileSync('/dev/stdin', 'utf8').trim().split(/\\s+/);\nlet p = 0;\nconst n = Number(tokens[p++]), m = Number(tokens[p++]), src = Number(tokens[p++]), dst = Number(tokens[p++]), k = Number(tokens[p++]);\nconst edges = [];\nfor (let i = 0; i < m; i++) edges.push([Number(tokens[p++]), Number(tokens[p++]), Number(tokens[p++])]);\nconst INF = 1e15;\nlet dist = new Array(n + 1).fill(INF);\ndist[src] = 0;\nfor (let step = 0; step <= k; step++) {\n  const nxt = dist.slice();\n  for (let i = 0; i < m; i++) {\n    const u = edges[i][0], v = edges[i][1], w = edges[i][2];\n    if (dist[u] + w < nxt[v]) nxt[v] = dist[u] + w;\n  }\n  dist = nxt;\n}\nconsole.log(dist[dst] >= INF ? -1 : dist[dst]);\n",
  'long long n, m, src, dst, k;\ncin >> n >> m >> src >> dst >> k;\nvector<tuple<long long, long long, long long>> edges(m);\nfor (long long i = 0; i < m; i++) {\n    long long u, v, w; cin >> u >> v >> w;\n    edges[i] = make_tuple(u, v, w);\n}\nconst long long INF = 1000000000000000LL;\nvector<long long> dist(n + 1, INF);\ndist[src] = 0;\nfor (long long step = 0; step <= k; step++) {\n    vector<long long> nxt = dist;\n    for (const auto& e : edges) {\n        long long u = get<0>(e), v = get<1>(e), w = get<2>(e);\n        if (dist[u] + w < nxt[v]) nxt[v] = dist[u] + w;\n    }\n    dist.swap(nxt);\n}\ncout << (dist[dst] >= INF ? -1 : dist[dst]) << "\\n";',
  explain='With 1 stop (up to 2 edges), 1 -> 2 -> 4 costs 100 + 600 = 700.',
  starters_override=override_edges(True, ('src', 'dst', 'k'))),

P('apsp-queries', 'All-Pairs Shortest Path Queries', 'e04-shortest-paths-and-ordering', 120, 110, ['graphs', 'shortest-path', 'dp'],
  'Given a directed weighted graph with `n` vertices (`1..n`), `m` edges with positive weights, and `q` queries `(u, v)`, answer each query with the shortest path distance from `u` to `v` (or `-1` if unreachable; distance from `u` to `u` is `0`). Use Floyd-Warshall preprocessing.',
  'Line 1: three integers `n`, `m`, `q`.\nNext `m` lines: three integers `u`, `v`, `w`.\nNext `q` lines: two integers `u`, `v`.',
  '`q` lines, each containing the shortest distance from `u` to `v`, or `-1`.',
  '1 <= n <= 120\n0 <= m <= 2000\n1 <= q <= 3000\n1 <= w <= 10^6',
  [],
  [
      '4 4 4\n1 2 5\n2 3 3\n1 3 10\n3 4 2\n1 3\n1 4\n4 1\n2 2',
      '3 2 3\n1 2 4\n1 2 2\n1 2\n2 1\n3 3',
      '1 0 1\n1 1',
      '3 3 3\n1 2 1\n2 3 2\n3 1 3\n1 3\n3 2\n2 1',
      '4 0 2\n1 2\n4 4',
      '3 4 3\n1 2 100\n2 3 100\n1 3 50\n3 2 10\n1 2\n1 3\n2 1',
      '4 5 4\n1 2 2\n2 4 2\n1 3 5\n3 4 1\n2 3 1\n1 4\n1 3\n2 4\n3 1',
      _make_apsp_large(),
  ],
  'import sys\ndata = list(map(int, sys.stdin.buffer.read().split()))\nn, m, q = data[0], data[1], data[2]\nINF = 10**15\nd = [[INF] * (n + 1) for _ in range(n + 1)]\nfor i in range(1, n + 1):\n    d[i][i] = 0\nidx = 3\nfor _ in range(m):\n    u, v, w = data[idx], data[idx + 1], data[idx + 2]\n    idx += 3\n    if w < d[u][v]:\n        d[u][v] = w\nfor k in range(1, n + 1):\n    dk = d[k]\n    for i in range(1, n + 1):\n        dik = d[i][k]\n        if dik == INF:\n            continue\n        di = d[i]\n        for j in range(1, n + 1):\n            nd = dik + dk[j]\n            if nd < di[j]:\n                di[j] = nd\nout = []\nfor _ in range(q):\n    u, v = data[idx], data[idx + 1]\n    idx += 2\n    ans = d[u][v]\n    out.append(str(-1 if ans >= INF else ans))\nprint("\\n".join(out))\n',
  "const tokens = require('fs').readFileSync('/dev/stdin', 'utf8').trim().split(/\\s+/);\nlet p = 0;\nconst n = Number(tokens[p++]), m = Number(tokens[p++]), q = Number(tokens[p++]);\nconst INF = 1e15;\nconst d = Array.from({length: n + 1}, function() { return new Array(n + 1).fill(INF); });\nfor (let i = 1; i <= n; i++) d[i][i] = 0;\nfor (let i = 0; i < m; i++) {\n  const u = Number(tokens[p++]), v = Number(tokens[p++]), w = Number(tokens[p++]);\n  if (w < d[u][v]) d[u][v] = w;\n}\nfor (let k = 1; k <= n; k++) {\n  const dk = d[k];\n  for (let i = 1; i <= n; i++) {\n    const dik = d[i][k];\n    if (dik === INF) continue;\n    const di = d[i];\n    for (let j = 1; j <= n; j++) {\n      const nd = dik + dk[j];\n      if (nd < di[j]) di[j] = nd;\n    }\n  }\n}\nconst out = [];\nfor (let i = 0; i < q; i++) {\n  const u = Number(tokens[p++]), v = Number(tokens[p++]);\n  out.push(d[u][v] >= INF ? -1 : d[u][v]);\n}\nconsole.log(out.join('\\n'));\n",
  'long long n, m, q;\ncin >> n >> m >> q;\nconst long long INF = 1000000000000000LL;\nvector<vector<long long>> d(n + 1, vector<long long>(n + 1, INF));\nfor (long long i = 1; i <= n; i++) d[i][i] = 0;\nfor (long long i = 0; i < m; i++) {\n    long long u, v, w; cin >> u >> v >> w;\n    d[u][v] = min(d[u][v], w);\n}\nfor (long long k = 1; k <= n; k++)\n    for (long long i = 1; i <= n; i++)\n        if (d[i][k] < INF)\n            for (long long j = 1; j <= n; j++)\n                d[i][j] = min(d[i][j], d[i][k] + d[k][j]);\nfor (long long i = 0; i < q; i++) {\n    long long u, v; cin >> u >> v;\n    cout << (d[u][v] >= INF ? -1 : d[u][v]) << "\\n";\n}',
  explain='1 -> 2 -> 3 costs 8 (better than direct 10); 1 -> 4 costs 10.',
  starters_override=override_apsp()),

# ---------------------------------------------------------------- E5: union-find and mst (110 XP)
P('union-find-queries', 'Union-Find Queries', 'e05-union-find-and-mst', 121, 110, ['union-find', 'graphs'],
  'Maintain `n` elements (`1` to `n`), initially each in its own singleton set, and process `q` queries:\n- `UNION u v`: merge the sets containing `u` and `v` (produces no output)\n- `CONNECTED u v`: print `Yes` if `u` and `v` belong to the same set, otherwise `No`',
  'Line 1: two integers `n` and `q`.\nNext `q` lines: either `UNION u v` or `CONNECTED u v`.',
  'One line (`Yes` or `No`) per `CONNECTED` query.',
  '1 <= n, q <= 5 * 10^4\n1 <= u, v <= n',
  [],
  [
      '5 6\nCONNECTED 1 2\nUNION 1 2\nUNION 2 3\nCONNECTED 1 3\nCONNECTED 3 4\nUNION 4 5',
      '3 3\nCONNECTED 1 1\nUNION 1 3\nCONNECTED 3 1',
      '4 4\nUNION 1 2\nUNION 3 4\nCONNECTED 1 4\nUNION 2 3',
      '4 5\nUNION 1 2\nUNION 3 4\nUNION 2 3\nCONNECTED 1 4\nCONNECTED 2 4',
      '2 2\nUNION 1 2\nCONNECTED 1 2',
      '5 4\nCONNECTED 1 5\nUNION 1 5\nUNION 5 1\nCONNECTED 1 5',
      '6 5\nUNION 1 2\nUNION 3 4\nUNION 5 6\nCONNECTED 2 5\nCONNECTED 3 4',
      _make_dsu_queries_large(),
  ],
  'import sys\nlines = sys.stdin.read().splitlines()\nn, q = map(int, lines[0].split())\npar = list(range(n + 1))\nsz = [1] * (n + 1)\ndef find(x):\n    while par[x] != x:\n        par[x] = par[par[x]]\n        x = par[x]\n    return x\nout = []\nfor i in range(1, q + 1):\n    parts = lines[i].split()\n    u, v = int(parts[1]), int(parts[2])\n    ru, rv = find(u), find(v)\n    if parts[0] == "UNION":\n        if ru != rv:\n            if sz[ru] < sz[rv]: ru, rv = rv, ru\n            par[rv] = ru\n            sz[ru] += sz[rv]\n    else:\n        out.append("Yes" if ru == rv else "No")\nif out:\n    print("\\n".join(out))\n',
  JS_IN + "const [n, q] = lines[0].trim().split(/\\s+/).map(Number);\nconst par = new Array(n + 1), sz = new Array(n + 1);\nfor (let i = 0; i <= n; i++) { par[i] = i; sz[i] = 1; }\nfunction find(x) {\n  while (par[x] !== x) { par[x] = par[par[x]]; x = par[x]; }\n  return x;\n}\nconst out = [];\nfor (let i = 1; i <= q; i++) {\n  const parts = lines[i].trim().split(/\\s+/);\n  let ru = find(Number(parts[1])), rv = find(Number(parts[2]));\n  if (parts[0] === 'UNION') {\n    if (ru !== rv) {\n      if (sz[ru] < sz[rv]) { const t = ru; ru = rv; rv = t; }\n      par[rv] = ru; sz[ru] += sz[rv];\n    }\n  } else {\n    out.push(ru === rv ? 'Yes' : 'No');\n  }\n}\nif (out.length > 0) console.log(out.join('\\n'));\n",
  'long long n, q;\ncin >> n >> q;\nvector<long long> par(n + 1), sz(n + 1, 1);\nfor (long long i = 0; i <= n; i++) par[i] = i;\nauto find_r = [&](long long x) {\n    while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; }\n    return x;\n};\nfor (long long i = 0; i < q; i++) {\n    string cmd; long long u, v; cin >> cmd >> u >> v;\n    long long ru = find_r(u), rv = find_r(v);\n    if (cmd == "UNION") {\n        if (ru != rv) {\n            if (sz[ru] < sz[rv]) swap(ru, rv);\n            par[rv] = ru; sz[ru] += sz[rv];\n        }\n    } else {\n        cout << (ru == rv ? "Yes" : "No") << "\\n";\n    }\n}',
  explain='1 and 3 become connected after merging (1,2) and (2,3).',
  starters_override=override_dsu_queries(),
  brute='import sys\nlines = sys.stdin.read().splitlines()\nn, q = map(int, lines[0].split())\ncomp = list(range(n + 1))\nfor i in range(1, q + 1):\n    cmd, su, sv = lines[i].split()\n    u, v = int(su), int(sv)\n    if cmd == "UNION":\n        cu, cv = comp[u], comp[v]\n        if cu != cv:\n            for x in range(1, n + 1):\n                if comp[x] == cv:\n                    comp[x] = cu\n    else:\n        print("Yes" if comp[u] == comp[v] else "No")\n'),

P('mst-kruskal', 'Minimum Spanning Tree (Kruskal)', 'e05-union-find-and-mst', 122, 110, ['graphs', 'union-find', 'mst'],
  'Given an undirected weighted graph with `n` vertices (`1..n`) and `m` edges, find the total weight of a **Minimum Spanning Tree** using Kruskal\'s algorithm. If the graph is disconnected so no spanning tree exists, print `-1`.',
  'Line 1: two integers `n` and `m`.\nNext `m` lines: three integers `u`, `v`, `w`.',
  'One integer: the minimum spanning tree total weight, or `-1`.',
  '1 <= n <= 10^4\n0 <= m <= 2 * 10^4\n1 <= w <= 10^6',
  [],
  [
      '4 5\n1 2 1\n1 3 4\n2 3 2\n2 4 5\n3 4 3',
      '4 2\n1 2 3\n3 4 7',
      '1 0',
      '3 3\n1 2 10\n1 2 5\n2 3 8',
      '5 4\n1 2 10\n2 3 20\n3 4 30\n4 5 40',
      '3 0',
      '4 6\n1 2 4\n1 3 4\n1 4 4\n2 3 4\n2 4 4\n3 4 4',
      _make_weighted_graph(5000, 12000, directed=False),
  ],
  'import sys\ndata = list(map(int, sys.stdin.buffer.read().split()))\nn, m = data[0], data[1]\nedges = []\nidx = 2\nfor _ in range(m):\n    edges.append((data[idx + 2], data[idx], data[idx + 1]))\n    idx += 3\nedges.sort()\npar = list(range(n + 1))\nsz = [1] * (n + 1)\ndef find(x):\n    while par[x] != x:\n        par[x] = par[par[x]]\n        x = par[x]\n    return x\ntotal, used = 0, 0\nfor w, u, v in edges:\n    ru, rv = find(u), find(v)\n    if ru != rv:\n        if sz[ru] < sz[rv]: ru, rv = rv, ru\n        par[rv] = ru\n        sz[ru] += sz[rv]\n        total += w\n        used += 1\n        if used == n - 1:\n            break\nprint(total if used == n - 1 else -1)\n',
  "const tokens = require('fs').readFileSync('/dev/stdin', 'utf8').trim().split(/\\s+/);\nlet p = 0;\nconst n = Number(tokens[p++]), m = Number(tokens[p++]);\nconst edges = [];\nfor (let i = 0; i < m; i++) {\n  const u = Number(tokens[p++]), v = Number(tokens[p++]), w = Number(tokens[p++]);\n  edges.push([w, u, v]);\n}\nedges.sort(function(a, b) { return a[0] - b[0]; });\nconst par = new Array(n + 1), sz = new Array(n + 1);\nfor (let i = 0; i <= n; i++) { par[i] = i; sz[i] = 1; }\nfunction find(x) {\n  while (par[x] !== x) { par[x] = par[par[x]]; x = par[x]; }\n  return x;\n}\nlet total = 0, used = 0;\nfor (let i = 0; i < m; i++) {\n  let ru = find(edges[i][1]), rv = find(edges[i][2]);\n  if (ru !== rv) {\n    if (sz[ru] < sz[rv]) { const t = ru; ru = rv; rv = t; }\n    par[rv] = ru; sz[ru] += sz[rv];\n    total += edges[i][0]; used++;\n    if (used === n - 1) break;\n  }\n}\nconsole.log(used === n - 1 ? total : -1);\n",
  'long long n, m;\ncin >> n >> m;\nvector<tuple<long long, long long, long long>> edges(m);\nfor (long long i = 0; i < m; i++) {\n    long long u, v, w; cin >> u >> v >> w;\n    edges[i] = make_tuple(w, u, v);\n}\nsort(edges.begin(), edges.end());\nvector<long long> par(n + 1), sz(n + 1, 1);\nfor (long long i = 0; i <= n; i++) par[i] = i;\nauto find_r = [&](long long x) {\n    while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; }\n    return x;\n};\nlong long total = 0, used = 0;\nfor (const auto& e : edges) {\n    long long ru = find_r(get<1>(e)), rv = find_r(get<2>(e));\n    if (ru != rv) {\n        if (sz[ru] < sz[rv]) swap(ru, rv);\n        par[rv] = ru; sz[ru] += sz[rv];\n        total += get<0>(e); used++;\n        if (used == n - 1) break;\n    }\n}\ncout << (used == n - 1 ? total : -1) << "\\n";',
  explain='Pick edges (1,2)=1, (2,3)=2, (3,4)=3 -> total MST weight 6.',
  starters_override=override_edges(True)),

P('redundant-connection', 'Redundant Connection', 'e05-union-find-and-mst', 123, 110, ['graphs', 'union-find'],
  'An undirected graph with `n` vertices (`1..n`) was originally a tree, and one extra edge was added, giving `m = n` edges total. Find the edge in the input that creates a cycle (if processed sequentially in input order) and print it as `u v` exactly as it appeared in the input.',
  'Line 1: two integers `n` and `m` (`m = n`).\nNext `m` lines: two integers `u` and `v`.',
  'One line: the redundant edge `u v`.',
  '3 <= n = m <= 10^4',
  [],
  [
      '3 3\n1 2\n1 3\n2 3',
      '5 5\n1 2\n2 3\n3 4\n1 4\n1 5',
      '4 4\n1 2\n2 3\n3 1\n3 4',
      '4 4\n4 3\n3 2\n2 1\n4 1',
      '5 5\n1 2\n3 4\n4 5\n3 5\n2 3',
      '6 6\n1 2\n1 3\n2 4\n2 5\n3 6\n5 6',
      '4 4\n2 3\n3 4\n4 2\n1 2',
      _make_redundant_large(8000),
  ],
  'import sys\ndata = list(map(int, sys.stdin.buffer.read().split()))\nn, m = data[0], data[1]\npar = list(range(n + 1))\ndef find(x):\n    while par[x] != x:\n        par[x] = par[par[x]]\n        x = par[x]\n    return x\nidx = 2\nfor _ in range(m):\n    u, v = data[idx], data[idx + 1]\n    idx += 2\n    ru, rv = find(u), find(v)\n    if ru == rv:\n        print(u, v)\n        break\n    par[rv] = ru\n',
  "const tokens = require('fs').readFileSync('/dev/stdin', 'utf8').trim().split(/\\s+/);\nlet p = 0;\nconst n = Number(tokens[p++]), m = Number(tokens[p++]);\nconst par = new Array(n + 1);\nfor (let i = 0; i <= n; i++) par[i] = i;\nfunction find(x) {\n  while (par[x] !== x) { par[x] = par[par[x]]; x = par[x]; }\n  return x;\n}\nfor (let i = 0; i < m; i++) {\n  const u = Number(tokens[p++]), v = Number(tokens[p++]);\n  const ru = find(u), rv = find(v);\n  if (ru === rv) { console.log(u + ' ' + v); break; }\n  par[rv] = ru;\n}\n",
  'long long n, m;\ncin >> n >> m;\nvector<long long> par(n + 1);\nfor (long long i = 0; i <= n; i++) par[i] = i;\nauto find_r = [&](long long x) {\n    while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; }\n    return x;\n};\nfor (long long i = 0; i < m; i++) {\n    long long u, v; cin >> u >> v;\n    long long ru = find_r(u), rv = find_r(v);\n    if (ru == rv) { cout << u << " " << v << "\\n"; break; }\n    par[rv] = ru;\n}',
  explain='Edges (1,2) and (1,3) already connect 2 and 3, so (2,3) completes the cycle.',
  starters_override=override_edges(False)),

P('largest-component-size', 'Largest Component Size', 'e05-union-find-and-mst', 124, 110, ['graphs', 'union-find'],
  'Given an undirected graph with `n` vertices (`1..n`) and `m` edges, track component sizes using Union-Find and print the **number of vertices in the largest connected component**.',
  'Line 1: two integers `n` and `m`.\nNext `m` lines: two integers `u` and `v`.',
  'One integer: size of the largest connected component.',
  '1 <= n <= 10^4\n0 <= m <= 2 * 10^4',
  [],
  [
      '6 4\n1 2\n2 3\n4 5\n5 6',
      '5 0',
      '1 0',
      '7 4\n1 2\n2 3\n3 1\n4 5',
      '5 4\n1 2\n1 3\n1 4\n1 5',
      '6 3\n1 2\n3 4\n5 6',
      '6 5\n1 2\n2 3\n3 4\n5 6\n4 5',
      _make_undirected_graph(8000, 10000),
  ],
  'import sys\ndata = list(map(int, sys.stdin.buffer.read().split()))\nn, m = data[0], data[1]\npar = list(range(n + 1))\nsz = [1] * (n + 1)\ndef find(x):\n    while par[x] != x:\n        par[x] = par[par[x]]\n        x = par[x]\n    return x\nbest = 1\nidx = 2\nfor _ in range(m):\n    u, v = data[idx], data[idx + 1]\n    idx += 2\n    ru, rv = find(u), find(v)\n    if ru != rv:\n        if sz[ru] < sz[rv]: ru, rv = rv, ru\n        par[rv] = ru\n        sz[ru] += sz[rv]\n        if sz[ru] > best:\n            best = sz[ru]\nprint(best)\n',
  "const tokens = require('fs').readFileSync('/dev/stdin', 'utf8').trim().split(/\\s+/);\nlet p = 0;\nconst n = Number(tokens[p++]), m = Number(tokens[p++]);\nconst par = new Array(n + 1), sz = new Array(n + 1);\nfor (let i = 0; i <= n; i++) { par[i] = i; sz[i] = 1; }\nfunction find(x) {\n  while (par[x] !== x) { par[x] = par[par[x]]; x = par[x]; }\n  return x;\n}\nlet best = 1;\nfor (let i = 0; i < m; i++) {\n  let ru = find(Number(tokens[p++])), rv = find(Number(tokens[p++]));\n  if (ru !== rv) {\n    if (sz[ru] < sz[rv]) { const t = ru; ru = rv; rv = t; }\n    par[rv] = ru; sz[ru] += sz[rv];\n    if (sz[ru] > best) best = sz[ru];\n  }\n}\nconsole.log(best);\n",
  'long long n, m;\ncin >> n >> m;\nvector<long long> par(n + 1), sz(n + 1, 1);\nfor (long long i = 0; i <= n; i++) par[i] = i;\nauto find_r = [&](long long x) {\n    while (par[x] != x) { par[x] = par[par[x]]; x = par[x]; }\n    return x;\n};\nlong long best = 1;\nfor (long long i = 0; i < m; i++) {\n    long long u, v; cin >> u >> v;\n    long long ru = find_r(u), rv = find_r(v);\n    if (ru != rv) {\n        if (sz[ru] < sz[rv]) swap(ru, rv);\n        par[rv] = ru; sz[ru] += sz[rv];\n        best = max(best, sz[ru]);\n    }\n}\ncout << best << "\\n";',
  explain='Both {1,2,3} and {4,5,6} have size 3.',
  starters_override=override_edges(False)),

P('connect-all-points-prim', 'Connect All Points (Prim)', 'e05-union-find-and-mst', 125, 110, ['graphs', 'mst'],
  'You are given `n` integer coordinates `(x, y)` on a 2D plane. The cost to connect two points `(x1, y1)` and `(x2, y2)` is their Manhattan distance `|x1 - x2| + |y1 - y2|`.\n\nFind the **minimum total cost** to connect all `n` points using Prim\'s algorithm.',
  'Line 1: integer `n`.\nNext `n` lines: two integers `x` and `y`.',
  'One integer: the minimum total connection cost.',
  '1 <= n <= 1200\n-10^6 <= x, y <= 10^6',
  [],
  [
      '5\n0 0\n2 2\n3 10\n5 2\n7 0',
      '3\n3 12\n-2 5\n-4 1',
      '1\n10 -5',
      '2\n0 0\n3 4',
      '4\n0 0\n0 0\n1 1\n1 1',
      '4\n0 0\n10 0\n0 10\n10 10',
      '5\n-1000000 -1000000\n1000000 1000000\n0 0\n-500 500\n500 -500',
      _make_points_large(900),
  ],
  'import sys\ndata = list(map(int, sys.stdin.buffer.read().split()))\nn = data[0]\nxs = [data[1 + 2 * i] for i in range(n)]\nys = [data[2 + 2 * i] for i in range(n)]\nINF = 10**15\nmin_d = [INF] * n\nused = [False] * n\nmin_d[0] = 0\ntotal = 0\nfor _ in range(n):\n    u = -1\n    best = INF\n    for i in range(n):\n        if not used[i] and min_d[i] < best:\n            best = min_d[i]\n            u = i\n    used[u] = True\n    total += best\n    xu, yu = xs[u], ys[u]\n    for v in range(n):\n        if not used[v]:\n            dx = xu - xs[v]\n            if dx < 0: dx = -dx\n            dy = yu - ys[v]\n            if dy < 0: dy = -dy\n            d = dx + dy\n            if d < min_d[v]:\n                min_d[v] = d\nprint(total)\n',
  "const tokens = require('fs').readFileSync('/dev/stdin', 'utf8').trim().split(/\\s+/);\nlet p = 0;\nconst n = Number(tokens[p++]);\nconst xs = new Array(n), ys = new Array(n);\nfor (let i = 0; i < n; i++) { xs[i] = Number(tokens[p++]); ys[i] = Number(tokens[p++]); }\nconst INF = 1e15;\nconst minD = new Array(n).fill(INF), used = new Uint8Array(n);\nminD[0] = 0;\nlet total = 0;\nfor (let step = 0; step < n; step++) {\n  let u = -1, best = INF;\n  for (let i = 0; i < n; i++) {\n    if (!used[i] && minD[i] < best) { best = minD[i]; u = i; }\n  }\n  used[u] = 1; total += best;\n  const xu = xs[u], yu = ys[u];\n  for (let v = 0; v < n; v++) {\n    if (!used[v]) {\n      const d = Math.abs(xu - xs[v]) + Math.abs(yu - ys[v]);\n      if (d < minD[v]) minD[v] = d;\n    }\n  }\n}\nconsole.log(total);\n",
  'long long n;\ncin >> n;\nvector<long long> xs(n), ys(n);\nfor (long long i = 0; i < n; i++) cin >> xs[i] >> ys[i];\nconst long long INF = 1000000000000000LL;\nvector<long long> minD(n, INF);\nvector<char> used(n, 0);\nminD[0] = 0;\nlong long total = 0;\nfor (long long step = 0; step < n; step++) {\n    long long u = -1, best = INF;\n    for (long long i = 0; i < n; i++) {\n        if (!used[i] && minD[i] < best) { best = minD[i]; u = i; }\n    }\n    used[u] = 1; total += best;\n    for (long long v = 0; v < n; v++) {\n        if (!used[v]) {\n            long long d = llabs(xs[u] - xs[v]) + llabs(ys[u] - ys[v]);\n            if (d < minD[v]) minD[v] = d;\n        }\n    }\n}\ncout << total << "\\n";',
  explain='Connecting (0,0)-(2,2) [4], (2,2)-(5,2) [3], (5,2)-(7,0) [4], (2,2)-(3,10) [9] gives 20.',
  starters_override=override_points()),
]
