"""Batch 06: Expert, tier 5 (chapters E6 to E10), 25 challenges."""
import random

BATCH = 'batch06'

JS_IN = "const lines = require('fs').readFileSync('/dev/stdin', 'utf8').split('\\n');\n"
CPP_H = (
    '#include <iostream>\n#include <string>\n#include <vector>\n'
    '#include <queue>\n#include <deque>\n#include <tuple>\n'
    '#include <algorithm>\n#include <iomanip>\n#include <limits>\n'
    '#include <functional>\n#include <unordered_map>\n'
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


def override_pair_list(first_var='n', second_var='cap', list_var='items'):
    return {
        'python': (
            f'{first_var}, {second_var} = map(int, input().split())\n'
            f'{list_var} = [tuple(map(int, input().split())) for _ in range({first_var})]\n\n'
            '# Write your code below. Use print(...) to show your answer.\n'
        ),
        'javascript': (
            "const fs = require('fs');\n"
            "const lines = fs.readFileSync('/dev/stdin', 'utf8').split('\\n');\n"
            f"const [{first_var}, {second_var}] = lines[0].trim().split(/\\s+/).map(Number);\n"
            f'const {list_var} = lines.slice(1, 1 + {first_var}).map(function(l) {{\n'
            "  return l.trim().split(/\\s+/).map(Number);\n"
            '});\n\n'
            '// Write your code below. Use console.log(...) to show your answer.\n'
        ),
        'cpp': (
            '#include <iostream>\n#include <vector>\n#include <utility>\nusing namespace std;\n\n'
            'int main() {\n'
            f'    long long {first_var}, {second_var};\n'
            f'    cin >> {first_var} >> {second_var};\n'
            f'    vector<pair<long long, long long>> {list_var}({first_var});\n'
            f'    for (long long i = 0; i < {first_var}; i++) cin >> {list_var}[i].first >> {list_var}[i].second;\n\n'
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


def override_trie():
    return {
        'python': (
            'n, q = map(int, input().split())\n'
            'words = [input().strip() for _ in range(n)]\n'
            'queries = [input().strip() for _ in range(q)]\n\n'
            '# Write your code below. Use print(...) to show your answer.\n'
        ),
        'javascript': (
            "const fs = require('fs');\n"
            "const lines = fs.readFileSync('/dev/stdin', 'utf8').split('\\n');\n"
            "const [n, q] = lines[0].trim().split(/\\s+/).map(Number);\n"
            'const words = lines.slice(1, 1 + n).map(function(l) { return l.trim(); });\n'
            'const queries = lines.slice(1 + n, 1 + n + q).map(function(l) { return l.trim(); });\n\n'
            '// Write your code below. Use console.log(...) to show your answer.\n'
        ),
        'cpp': (
            '#include <iostream>\n#include <string>\n#include <vector>\nusing namespace std;\n\n'
            'int main() {\n'
            '    long long n, q;\n'
            '    cin >> n >> q;\n'
            '    vector<string> words(n), queries(q);\n'
            '    for (long long i = 0; i < n; i++) cin >> words[i];\n'
            '    for (long long i = 0; i < q; i++) cin >> queries[i];\n\n'
            '    // Write your code below. Use cout << ... << endl; to show your answer.\n\n'
            '    return 0;\n}\n'
        ),
    }


def override_fenwick():
    return {
        'python': (
            'n, q = map(int, input().split())\n'
            'nums = list(map(int, input().split()))\n'
            'ops = [input().split() for _ in range(q)]\n\n'
            '# Write your code below. Use print(...) to show your answer.\n'
        ),
        'javascript': (
            "const fs = require('fs');\n"
            "const lines = fs.readFileSync('/dev/stdin', 'utf8').split('\\n');\n"
            "const [n, q] = lines[0].trim().split(/\\s+/).map(Number);\n"
            "const nums = (lines[1] || '').trim().split(/\\s+/).filter(Boolean).map(Number);\n"
            'const ops = lines.slice(2, 2 + q).map(function(l) { return l.trim().split(/\\s+/); });\n\n'
            '// Write your code below. Use console.log(...) to show your answer.\n'
        ),
        'cpp': (
            '#include <iostream>\n#include <string>\n#include <vector>\nusing namespace std;\n\n'
            'int main() {\n'
            '    long long n, q;\n'
            '    cin >> n >> q;\n'
            '    vector<long long> nums(n);\n'
            '    for (long long i = 0; i < n; i++) cin >> nums[i];\n'
            '    vector<string> cmds(q);\n'
            '    vector<long long> a(q), b(q);\n'
            '    for (long long i = 0; i < q; i++) cin >> cmds[i] >> a[i] >> b[i];\n\n'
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
    return item


_rng = random.Random(202606)


def _rand_ints(n, lo=-1000, hi=1000):
    return [_rng.randint(lo, hi) for _ in range(n)]


def _fmt_arr(arr):
    return f'{len(arr)}\n' + ' '.join(str(x) for x in arr)


def _make_knapsack_large():
    n, cap = 180, 4000
    lines = [f'{n} {cap}']
    for _ in range(n):
        lines.append(f'{_rng.randint(10, 400)} {_rng.randint(1, 5000)}')
    return '\n'.join(lines)


def _make_obstacle_grid(r, c):
    rows = []
    for i in range(r):
        row = []
        for j in range(c):
            if (i == 0 and j == 0) or (i == r - 1 and j == c - 1):
                row.append('0')
            else:
                row.append('1' if _rng.random() < 0.15 else '0')
        rows.append(' '.join(row))
    return f'{r} {c}\n' + '\n'.join(rows)


def _make_tsp_large(n=15):
    lines = [str(n)]
    for i in range(n):
        row = []
        for j in range(n):
            row.append('0' if i == j else str(_rng.randint(1, 500)))
        lines.append(' '.join(row))
    return '\n'.join(lines)


def _make_intervals_large(n=8000):
    lines = [str(n)]
    for _ in range(n):
        s = _rng.randint(0, 50000)
        e = s + _rng.randint(1, 300)
        lines.append(f'{s} {e}')
    return '\n'.join(lines)


def _make_trie_large():
    n, q = 4000, 4000
    alpha = 'abcdef'
    words = [''.join(_rng.choice(alpha) for _ in range(_rng.randint(3, 12))) for _ in range(n)]
    queries = [''.join(_rng.choice(alpha) for _ in range(_rng.randint(1, 5))) for _ in range(q)]
    return f'{n} {q}\n' + '\n'.join(words) + '\n' + '\n'.join(queries)


def _make_fenwick_large():
    n, q = 20000, 10000
    arr = _rand_ints(n, -1000, 1000)
    ops = []
    for _ in range(q):
        if _rng.random() < 0.15:
            ops.append(f'ADD {_rng.randint(1, n)} {_rng.randint(-500, 500)}')
        else:
            ops.append(f'SUM 1 {n - _rng.randint(0, 50)}')
    return f'{n} {q}\n' + ' '.join(str(x) for x in arr) + '\n' + '\n'.join(ops)


_large_rob = _rand_ints(10000, 0, 1000)
_large_lis = _rand_ints(20000, -100000, 100000)
_large_kadane = _rand_ints(18000, -1000, 1000)
_large_coins = '50 10000\n' + ' '.join(str(x) for x in sorted(_rng.sample(range(1, 400), 50)))
_large_str_800a = ''.join(_rng.choice('abcd') for _ in range(700))
_large_str_800b = ''.join(_rng.choice('abcd') for _ in range(700))
_large_window = f'35000 17500\n' + ' '.join(str(x) for x in _rand_ints(35000, -100000, 100000))
_large_rain = _rand_ints(18000, 0, 10000)

PROBLEMS = [
# ---------------------------------------------------------------- E6: DP 1D (110 XP)
P('climbing-stairs', 'Climbing Stairs', 'e06-dp-one-dimension', 126, 110, ['dp', 'math'],
  'You are climbing a staircase of `n` steps. Each move climbs either `1` step or `2` steps. Count the number of distinct ways to reach the top, modulo `1000003`.',
  'One integer `n`.',
  'One integer: number of ways modulo `1000003`.',
  '1 <= n <= 10^5',
  [('int', 'n')],
  ['3', '5', '1', '2', '10', '35', '1000', '100000'],
  'MOD = 1000003\nn = int(input())\na, b = 1, 1\nfor _ in range(n - 1):\n    a, b = b, (a + b) % MOD\nprint(b % MOD)\n',
  JS_IN + "const MOD = 1000003;\nconst n = parseInt(lines[0], 10);\nlet a = 1, b = 1;\nfor (let i = 1; i < n; i++) {\n  const c = (a + b) % MOD;\n  a = b; b = c;\n}\nconsole.log(b % MOD);\n",
  'const long long MOD = 1000003;\nlong long n;\ncin >> n;\nlong long a = 1, b = 1;\nfor (long long i = 1; i < n; i++) {\n    long long c = (a + b) % MOD;\n    a = b; b = c;\n}\ncout << (b % MOD) << "\\n";',
  explain='For 3 steps: (1+1+1), (1+2), (2+1) -> 3 ways.'),

P('house-robber', 'House Robber', 'e06-dp-one-dimension', 127, 110, ['dp', 'arrays'],
  'Given `n` houses along a street where house `i` holds `nums[i]` coins, choose a subset of houses to maximize total coins **without selecting any two adjacent houses**.',
  'Line 1: integer `n`.\nLine 2: `n` non-negative integers.',
  'One integer: the maximum sum of non-adjacent elements.',
  '1 <= n <= 10^4\n0 <= nums[i] <= 10^6',
  [('intlist', ['n', 'nums'])],
  [
      '5\n2 7 9 3 1',
      '4\n1 2 3 1',
      '1\n42',
      '2\n10 25',
      '4\n0 0 0 0',
      '6\n10 1 1 10 1 1',
      '4\n1000000 999999 1000000 1000000',
      _fmt_arr(_large_rob),
  ],
  'n = int(input())\nnums = list(map(int, input().split()))\nprev2 = prev1 = 0\nfor x in nums:\n    cur = prev1 if prev1 > prev2 + x else prev2 + x\n    prev2, prev1 = prev1, cur\nprint(prev1)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nlet prev2 = 0, prev1 = 0;\nfor (let i = 0; i < n; i++) {\n  const cur = prev1 > prev2 + nums[i] ? prev1 : prev2 + nums[i];\n  prev2 = prev1; prev1 = cur;\n}\nconsole.log(prev1);\n",
  'long long n;\ncin >> n;\nlong long prev2 = 0, prev1 = 0;\nfor (long long i = 0; i < n; i++) {\n    long long x; cin >> x;\n    long long cur = max(prev1, prev2 + x);\n    prev2 = prev1; prev1 = cur;\n}\ncout << prev1 << "\\n";',
  explain='Pick houses 0 (2), 2 (9), and 4 (1) for total 12.'),

P('minimum-coins', 'Minimum Coins', 'e06-dp-one-dimension', 128, 110, ['dp', 'arrays'],
  'Given `n` positive coin denominations (unlimited supply of each) and a target `amount`, compute the **minimum number of coins** needed to sum to `amount`, or `-1` if `amount` cannot be formed.',
  'Line 1: two integers `n` and `amount`.\nLine 2: `n` positive integers.',
  'One integer: minimum coin count, or `-1`.',
  '1 <= n <= 100\n0 <= amount <= 10^4\n1 <= coins[i] <= 10^4',
  [],
  [
      '3 11\n1 2 5',
      '1 3\n2',
      '3 0\n1 2 5',
      '3 6\n1 3 4',
      '2 7\n2 4',
      '4 15\n3 5 7 11',
      '3 9999\n2 4 6',
      _large_coins,
  ],
  'n, amount = map(int, input().split())\ncoins = list(map(int, input().split()))\nINF = amount + 1\ndp = [INF] * (amount + 1)\ndp[0] = 0\nfor c in coins:\n    for a in range(c, amount + 1):\n        if dp[a - c] + 1 < dp[a]:\n            dp[a] = dp[a - c] + 1\nprint(-1 if dp[amount] == INF else dp[amount])\n',
  JS_IN + "const [n, amount] = lines[0].trim().split(/\\s+/).map(Number);\nconst coins = lines[1].trim().split(/\\s+/).map(Number);\nconst INF = amount + 1;\nconst dp = new Array(amount + 1).fill(INF);\ndp[0] = 0;\nfor (let i = 0; i < n; i++) {\n  const c = coins[i];\n  for (let a = c; a <= amount; a++) {\n    if (dp[a - c] + 1 < dp[a]) dp[a] = dp[a - c] + 1;\n  }\n}\nconsole.log(dp[amount] === INF ? -1 : dp[amount]);\n",
  'long long n, amount;\ncin >> n >> amount;\nvector<long long> coins(n);\nfor (long long i = 0; i < n; i++) cin >> coins[i];\nlong long INF = amount + 1;\nvector<long long> dp(amount + 1, INF);\ndp[0] = 0;\nfor (long long c : coins)\n    for (long long a = c; a <= amount; a++)\n        dp[a] = min(dp[a], dp[a - c] + 1);\ncout << (dp[amount] == INF ? -1 : dp[amount]) << "\\n";',
  explain='11 = 5 + 5 + 1 -> 3 coins.',
  starters_override=override_n_k_list('amount', 'coins')),

P('longest-increasing-subsequence', 'Longest Increasing Subsequence', 'e06-dp-one-dimension', 129, 110, ['dp', 'binary-search'],
  'Given `n` integers, find the length of the **longest strictly increasing subsequence** in `O(n log n)` time.',
  'Line 1: integer `n`.\nLine 2: `n` integers.',
  'One integer: the length of the longest strictly increasing subsequence.',
  '1 <= n <= 2 * 10^4\n-10^9 <= nums[i] <= 10^9',
  [('intlist', ['n', 'nums'])],
  [
      '8\n10 9 2 5 3 7 101 18',
      '5\n7 7 7 7 7',
      '1\n-5',
      '5\n5 4 3 2 1',
      '6\n0 1 0 3 2 3',
      '6\n-10 -5 -8 -3 0 2',
      '4\n1 3 6 7',
      _fmt_arr(_large_lis),
  ],
  'from bisect import bisect_left\nn = int(input())\nnums = list(map(int, input().split()))\ntails = []\nfor x in nums:\n    i = bisect_left(tails, x)\n    if i == len(tails):\n        tails.append(x)\n    else:\n        tails[i] = x\nprint(len(tails))\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nconst tails = [];\nfor (let k = 0; k < n; k++) {\n  const x = nums[k];\n  let lo = 0, hi = tails.length;\n  while (lo < hi) {\n    const mid = (lo + hi) >> 1;\n    if (tails[mid] < x) lo = mid + 1;\n    else hi = mid;\n  }\n  if (lo === tails.length) tails.push(x);\n  else tails[lo] = x;\n}\nconsole.log(tails.length);\n",
  'long long n;\ncin >> n;\nvector<long long> tails;\nfor (long long i = 0; i < n; i++) {\n    long long x; cin >> x;\n    auto it = lower_bound(tails.begin(), tails.end(), x);\n    if (it == tails.end()) tails.push_back(x);\n    else *it = x;\n}\ncout << tails.size() << "\\n";',
  explain='[2, 3, 7, 101] (or [2, 3, 7, 18]) has length 4.',
  brute='n = int(input())\nnums = list(map(int, input().split()))\ndp = [1] * n\nfor i in range(n):\n    for j in range(i):\n        if nums[j] < nums[i] and dp[j] + 1 > dp[i]:\n            dp[i] = dp[j] + 1\nprint(max(dp))\n'),

P('maximum-subarray-sum', 'Maximum Subarray Sum', 'e06-dp-one-dimension', 130, 110, ['dp', 'arrays'],
  'Given `n` integers (which may include negative values), find the largest possible sum of any **non-empty** contiguous subarray using Kadane\'s algorithm.',
  'Line 1: integer `n`.\nLine 2: `n` integers.',
  'One integer: the maximum subarray sum.',
  '1 <= n <= 2 * 10^4\n-10^6 <= nums[i] <= 10^6',
  [('intlist', ['n', 'nums'])],
  [
      '9\n-2 1 -3 4 -1 2 1 -5 4',
      '4\n-8 -3 -6 -2',
      '1\n-100',
      '5\n5 4 -1 7 8',
      '4\n0 0 0 0',
      '5\n-1 -2 10 -1 5',
      '3\n1000000 1000000 -1',
      _fmt_arr(_large_kadane),
  ],
  'n = int(input())\nnums = list(map(int, input().split()))\ncur = best = nums[0]\nfor x in nums[1:]:\n    cur = x if x > cur + x else cur + x\n    if cur > best:\n        best = cur\nprint(best)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nlet cur = nums[0], best = nums[0];\nfor (let i = 1; i < n; i++) {\n  cur = nums[i] > cur + nums[i] ? nums[i] : cur + nums[i];\n  if (cur > best) best = cur;\n}\nconsole.log(best);\n",
  'long long n;\ncin >> n;\nlong long x; cin >> x;\nlong long cur = x, best = x;\nfor (long long i = 1; i < n; i++) {\n    cin >> x;\n    cur = max(x, cur + x);\n    best = max(best, cur);\n}\ncout << best << "\\n";',
  explain='Subarray [4, -1, 2, 1] has sum 6.',
  brute='n = int(input())\nnums = list(map(int, input().split()))\nbest = nums[0]\nfor i in range(n):\n    s = 0\n    for j in range(i, n):\n        s += nums[j]\n        if s > best:\n            best = s\nprint(best)\n'),

# ---------------------------------------------------------------- E7: DP 2D (125 XP)
P('zero-one-knapsack', '0/1 Knapsack', 'e07-dp-two-dimensions', 131, 125, ['dp'],
  'You have `n` items, each with a weight `w[i]` and value `v[i]`, and a knapsack with maximum capacity `cap`. You may take each item **at most once**.\n\nPrint the maximum total value you can pack with total weight at most `cap`.',
  'Line 1: two integers `n` and `cap`.\nNext `n` lines: two integers `w[i]` and `v[i]`.',
  'One integer: the maximum total value.',
  '1 <= n <= 200\n0 <= cap <= 5000\n1 <= w[i] <= 5000\n0 <= v[i] <= 10^6',
  [],
  [
      '4 5\n1 10\n2 15\n3 40\n4 50',
      '3 4\n5 10\n6 20\n7 30',
      '3 0\n1 10\n2 20\n3 30',
      '1 10\n10 99',
      '3 50\n10 60\n20 100\n30 120',
      '4 6\n2 3\n2 4\n3 5\n4 6',
      '3 10\n5 0\n5 100\n5 100',
      _make_knapsack_large(),
  ],
  'n, cap = map(int, input().split())\ndp = [0] * (cap + 1)\nfor _ in range(n):\n    w, v = map(int, input().split())\n    if w <= cap:\n        for c in range(cap, w - 1, -1):\n            if dp[c - w] + v > dp[c]:\n                dp[c] = dp[c - w] + v\nprint(max(dp))\n',
  JS_IN + "const [n, cap] = lines[0].trim().split(/\\s+/).map(Number);\nconst dp = new Array(cap + 1).fill(0);\nfor (let i = 1; i <= n; i++) {\n  const p = lines[i].trim().split(/\\s+/).map(Number);\n  const w = p[0], v = p[1];\n  for (let c = cap; c >= w; c--) {\n    if (dp[c - w] + v > dp[c]) dp[c] = dp[c - w] + v;\n  }\n}\nlet best = 0;\nfor (let c = 0; c <= cap; c++) if (dp[c] > best) best = dp[c];\nconsole.log(best);\n",
  'long long n, cap;\ncin >> n >> cap;\nvector<long long> dp(cap + 1, 0);\nfor (long long i = 0; i < n; i++) {\n    long long w, v; cin >> w >> v;\n    for (long long c = cap; c >= w; c--)\n        dp[c] = max(dp[c], dp[c - w] + v);\n}\ncout << *max_element(dp.begin(), dp.end()) << "\\n";',
  explain='Items (weight 2, val 15) and (weight 3, val 40) fill capacity 5 for value 55.',
  starters_override=override_pair_list('n', 'cap', 'items')),

P('longest-common-subsequence', 'Longest Common Subsequence', 'e07-dp-two-dimensions', 132, 125, ['dp', 'strings'],
  'Given two words `s` and `t`, compute the length of their **Longest Common Subsequence (LCS)** — a subsequence appears in both strings in the same relative order (not necessarily contiguous).',
  'Line 1: word `s`.\nLine 2: word `t`.',
  'One integer: length of the LCS.',
  '1 <= len(s), len(t) <= 800',
  [('line', 's'), ('line', 't')],
  [
      'abcde\nace',
      'abc\ndef',
      'a\na',
      'aaaa\naa',
      'aggtab\ngxtxayb',
      'xyz\nzyx',
      'abacaba\ncabac',
      _large_str_800a + '\n' + _large_str_800b,
  ],
  's = input().strip()\nt = input().strip()\nn, m = len(s), len(t)\ndp = [0] * (m + 1)\nfor ch in s:\n    prev = 0\n    for j in range(1, m + 1):\n        cur = dp[j]\n        if ch == t[j - 1]:\n            dp[j] = prev + 1\n        elif dp[j - 1] > dp[j]:\n            dp[j] = dp[j - 1]\n        prev = cur\nprint(dp[m])\n',
  JS_IN + "const s = lines[0].trim(), t = lines[1].trim();\nconst n = s.length, m = t.length;\nconst dp = new Array(m + 1).fill(0);\nfor (let i = 0; i < n; i++) {\n  let prev = 0;\n  for (let j = 1; j <= m; j++) {\n    const cur = dp[j];\n    if (s[i] === t[j - 1]) dp[j] = prev + 1;\n    else if (dp[j - 1] > dp[j]) dp[j] = dp[j - 1];\n    prev = cur;\n  }\n}\nconsole.log(dp[m]);\n",
  'string s, t;\ncin >> s >> t;\nsize_t m = t.size();\nvector<long long> dp(m + 1, 0);\nfor (char ch : s) {\n    long long prev = 0;\n    for (size_t j = 1; j <= m; j++) {\n        long long cur = dp[j];\n        if (ch == t[j - 1]) dp[j] = prev + 1;\n        else dp[j] = max(dp[j], dp[j - 1]);\n        prev = cur;\n    }\n}\ncout << dp[m] << "\\n";',
  explain='"ace" is a subsequence of both "abcde" and "ace" -> length 3.'),

P('edit-distance', 'Edit Distance', 'e07-dp-two-dimensions', 133, 125, ['dp', 'strings'],
  'Given two words `s` and `t`, compute the **minimum number of single-character operations** (insert, delete, or replace) required to transform `s` into `t`.',
  'Line 1: word `s`.\nLine 2: word `t`.',
  'One integer: the minimum edit distance.',
  '1 <= len(s), len(t) <= 750',
  [('line', 's'), ('line', 't')],
  [
      'horse\nros',
      'intention\nexecution',
      'same\nsame',
      'a\nabcde',
      'kitten\nsitting',
      'x\ny',
      'ab\nba',
      _large_str_800a + '\n' + _large_str_800b,
  ],
  's = input().strip()\nt = input().strip()\nn, m = len(s), len(t)\ndp = list(range(m + 1))\nfor i in range(1, n + 1):\n    prev = dp[0]\n    dp[0] = i\n    si = s[i - 1]\n    for j in range(1, m + 1):\n        cur = dp[j]\n        if si == t[j - 1]:\n            dp[j] = prev\n        else:\n            best = prev if prev < cur else cur\n            if dp[j - 1] < best:\n                best = dp[j - 1]\n            dp[j] = 1 + best\n        prev = cur\nprint(dp[m])\n',
  JS_IN + "const s = lines[0].trim(), t = lines[1].trim();\nconst n = s.length, m = t.length;\nconst dp = new Array(m + 1);\nfor (let j = 0; j <= m; j++) dp[j] = j;\nfor (let i = 1; i <= n; i++) {\n  let prev = dp[0];\n  dp[0] = i;\n  for (let j = 1; j <= m; j++) {\n    const cur = dp[j];\n    if (s[i - 1] === t[j - 1]) dp[j] = prev;\n    else dp[j] = 1 + Math.min(prev, cur, dp[j - 1]);\n    prev = cur;\n  }\n}\nconsole.log(dp[m]);\n",
  'string s, t;\ncin >> s >> t;\nsize_t n = s.size(), m = t.size();\nvector<long long> dp(m + 1);\nfor (size_t j = 0; j <= m; j++) dp[j] = (long long)j;\nfor (size_t i = 1; i <= n; i++) {\n    long long prev = dp[0];\n    dp[0] = (long long)i;\n    for (size_t j = 1; j <= m; j++) {\n        long long cur = dp[j];\n        if (s[i - 1] == t[j - 1]) dp[j] = prev;\n        else dp[j] = 1 + min({prev, cur, dp[j - 1]});\n        prev = cur;\n    }\n}\ncout << dp[m] << "\\n";',
  explain='horse -> rorse (replace h->r) -> rose (delete r) -> ros (delete e): 3 edits.'),

P('grid-paths-with-obstacles', 'Grid Paths With Obstacles', 'e07-dp-two-dimensions', 134, 125, ['dp', 'matrices'],
  'You start at the top-left cell `(0, 0)` of an `r x c` grid and want to reach the bottom-right cell `(r - 1, c - 1)`, moving only **right** or **down**. Cells with `1` are blocked obstacles and `0` are open.\n\nPrint the number of distinct valid paths modulo `1000003` (print `0` if the start or destination is blocked).',
  'Line 1: two integers `r` and `c`.\nNext `r` lines: `c` integers (`0` or `1`).',
  'One integer: valid paths modulo `1000003`.',
  '1 <= r, c <= 200',
  [('matrix', ['r', 'c', 'grid'])],
  [
      '3 3\n0 0 0\n0 1 0\n0 0 0',
      '2 2\n1 0\n0 0',
      '1 1\n0',
      '1 1\n1',
      '2 3\n0 0 0\n0 0 1',
      '3 3\n0 0 0\n0 0 0\n0 0 0',
      '4 4\n0 1 0 0\n0 0 0 1\n1 0 0 0\n0 0 1 0',
      _make_obstacle_grid(120, 120),
  ],
  'MOD = 1000003\nr, c = map(int, input().split())\ngrid = [list(map(int, input().split())) for _ in range(r)]\ndp = [0] * c\ndp[0] = 0 if grid[0][0] == 1 else 1\nfor i in range(r):\n    for j in range(c):\n        if grid[i][j] == 1:\n            dp[j] = 0\n        elif j > 0:\n            dp[j] = (dp[j] + dp[j - 1]) % MOD\nprint(dp[c - 1])\n',
  JS_IN + "const MOD = 1000003;\nconst [r, c] = lines[0].trim().split(/\\s+/).map(Number);\nconst grid = lines.slice(1, 1 + r).map(function(l) { return l.trim().split(/\\s+/).map(Number); });\nconst dp = new Array(c).fill(0);\ndp[0] = grid[0][0] === 1 ? 0 : 1;\nfor (let i = 0; i < r; i++) {\n  for (let j = 0; j < c; j++) {\n    if (grid[i][j] === 1) dp[j] = 0;\n    else if (j > 0) dp[j] = (dp[j] + dp[j - 1]) % MOD;\n  }\n}\nconsole.log(dp[c - 1]);\n",
  'const long long MOD = 1000003;\nlong long r, c;\ncin >> r >> c;\nvector<vector<int>> grid(r, vector<int>(c));\nfor (long long i = 0; i < r; i++)\n    for (long long j = 0; j < c; j++) cin >> grid[i][j];\nvector<long long> dp(c, 0);\ndp[0] = (grid[0][0] == 1) ? 0 : 1;\nfor (long long i = 0; i < r; i++) {\n    for (long long j = 0; j < c; j++) {\n        if (grid[i][j] == 1) dp[j] = 0;\n        else if (j > 0) dp[j] = (dp[j] + dp[j - 1]) % MOD;\n    }\n}\ncout << dp[c - 1] << "\\n";',
  explain='Only two paths avoid the center obstacle: right-right-down-down and down-down-right-right.'),

P('equal-subset-sum-partition', 'Equal Subset Sum Partition', 'e07-dp-two-dimensions', 135, 125, ['dp', 'arrays'],
  'Given `n` positive integers, determine whether the array can be split into **two non-empty subsets with equal sums**.\n\nPrint `Yes` if possible, otherwise `No`.',
  'Line 1: integer `n`.\nLine 2: `n` positive integers.',
  'Print `Yes` or `No`.',
  '1 <= n <= 200\n1 <= nums[i] <= 500',
  [('intlist', ['n', 'nums'])],
  [
      '4\n1 5 11 5',
      '4\n1 2 3 5',
      '1\n10',
      '2\n4 4',
      '5\n2 2 2 2 8',
      '4\n3 1 1 2',
      '6\n1 2 3 4 5 5',
      '150\n' + ' '.join(['100'] * 150),
  ],
  'n = int(input())\nnums = list(map(int, input().split()))\ntotal = sum(nums)\nif total % 2 == 1:\n    print("No")\nelse:\n    target = total // 2\n    dp = [False] * (target + 1)\n    dp[0] = True\n    for x in nums:\n        if x <= target:\n            for s in range(target, x - 1, -1):\n                if dp[s - x]:\n                    dp[s] = True\n    print("Yes" if dp[target] else "No")\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nlet total = 0;\nfor (let i = 0; i < n; i++) total += nums[i];\nif (total % 2 === 1) {\n  console.log('No');\n} else {\n  const target = total / 2;\n  const dp = new Uint8Array(target + 1);\n  dp[0] = 1;\n  for (let i = 0; i < n; i++) {\n    const x = nums[i];\n    for (let s = target; s >= x; s--) {\n      if (dp[s - x]) dp[s] = 1;\n    }\n  }\n  console.log(dp[target] ? 'Yes' : 'No');\n}\n",
  'long long n;\ncin >> n;\nvector<long long> nums(n);\nlong long total = 0;\nfor (long long i = 0; i < n; i++) { cin >> nums[i]; total += nums[i]; }\nif (total % 2 == 1) {\n    cout << "No\\n";\n} else {\n    long long target = total / 2;\n    vector<char> dp(target + 1, 0);\n    dp[0] = 1;\n    for (long long x : nums)\n        for (long long s = target; s >= x; s--)\n            if (dp[s - x]) dp[s] = 1;\n    cout << (dp[target] ? "Yes" : "No") << "\\n";\n}',
  explain='{1, 5, 5} and {11} both sum to 11.'),

# ---------------------------------------------------------------- E8: backtracking and bitmasks (130 XP)
P('all-subsets', 'All Subsets', 'e08-backtracking-and-bitmasks', 136, 130, ['backtracking', 'bitmask'],
  'Given `n` **strictly increasing** distinct integers, generate all `2^n` subsets using backtracking.\n\nPrint them in **lexicographical order**, one subset per line with space-separated elements. For the empty subset, print `EMPTY`.',
  'Line 1: integer `n`.\nLine 2: `n` strictly increasing integers.',
  '`2^n` lines in lexicographical order (`EMPTY` for the empty subset).',
  '1 <= n <= 10\n-10^5 <= nums[i] <= 10^5',
  [('intlist', ['n', 'nums'])],
  [
      '3\n1 2 3',
      '1\n7',
      '2\n-5 10',
      '4\n1 2 3 4',
      '3\n-3 0 3',
      '5\n2 4 6 8 10',
      '6\n1 2 3 4 5 6',
      '10\n1 2 3 4 5 6 7 8 9 10',
  ],
  'n = int(input())\nnums = list(map(int, input().split()))\nout = []\ncur = []\ndef dfs(idx):\n    out.append(" ".join(map(str, cur)) if cur else "EMPTY")\n    for i in range(idx, n):\n        cur.append(nums[i])\n        dfs(i + 1)\n        cur.pop()\ndfs(0)\nprint("\\n".join(out))\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nconst out = [], cur = [];\nfunction dfs(idx) {\n  out.push(cur.length ? cur.join(' ') : 'EMPTY');\n  for (let i = idx; i < n; i++) {\n    cur.push(nums[i]);\n    dfs(i + 1);\n    cur.pop();\n  }\n}\ndfs(0);\nconsole.log(out.join('\\n'));\n",
  'long long n;\ncin >> n;\nvector<long long> nums(n);\nfor (long long i = 0; i < n; i++) cin >> nums[i];\nvector<long long> cur;\nfunction<void(long long)> dfs = [&](long long idx) {\n    if (cur.empty()) {\n        cout << "EMPTY\\n";\n    } else {\n        for (size_t i = 0; i < cur.size(); i++) {\n            if (i > 0) cout << " ";\n            cout << cur[i];\n        }\n        cout << "\\n";\n    }\n    for (long long i = idx; i < n; i++) {\n        cur.push_back(nums[i]);\n        dfs(i + 1);\n        cur.pop_back();\n    }\n};\ndfs(0);',
  explain='Subsets of [1, 2, 3] in lexicographical order: EMPTY, 1, 1 2, 1 2 3, 1 3, 2, 2 3, 3.'),

P('all-permutations', 'All Permutations', 'e08-backtracking-and-bitmasks', 137, 130, ['backtracking'],
  'Given `n` **strictly increasing** distinct integers, print all `n!` permutations in **lexicographical order**, one permutation per line with space-separated values.',
  'Line 1: integer `n`.\nLine 2: `n` strictly increasing integers.',
  '`n!` lines in lexicographical order.',
  '1 <= n <= 7\n-10^5 <= nums[i] <= 10^5',
  [('intlist', ['n', 'nums'])],
  [
      '3\n1 2 3',
      '1\n9',
      '2\n-1 4',
      '4\n10 20 30 40',
      '3\n-5 0 5',
      '5\n1 2 3 4 5',
      '6\n1 2 3 4 5 6',
      '7\n1 2 3 4 5 6 7',
  ],
  'n = int(input())\nnums = list(map(int, input().split()))\nused = [False] * n\ncur = []\nout = []\ndef dfs():\n    if len(cur) == n:\n        out.append(" ".join(map(str, cur)))\n        return\n    for i in range(n):\n        if not used[i]:\n            used[i] = True\n            cur.append(nums[i])\n            dfs()\n            cur.pop()\n            used[i] = False\ndfs()\nprint("\\n".join(out))\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nconst used = new Uint8Array(n), cur = [], out = [];\nfunction dfs() {\n  if (cur.length === n) { out.push(cur.join(' ')); return; }\n  for (let i = 0; i < n; i++) {\n    if (!used[i]) {\n      used[i] = 1; cur.push(nums[i]); dfs(); cur.pop(); used[i] = 0;\n    }\n  }\n}\ndfs();\nconsole.log(out.join('\\n'));\n",
  'long long n;\ncin >> n;\nvector<long long> nums(n);\nfor (long long i = 0; i < n; i++) cin >> nums[i];\nvector<char> used(n, 0);\nvector<long long> cur;\nfunction<void()> dfs = [&]() {\n    if ((long long)cur.size() == n) {\n        for (size_t i = 0; i < cur.size(); i++) {\n            if (i > 0) cout << " ";\n            cout << cur[i];\n        }\n        cout << "\\n";\n        return;\n    }\n    for (long long i = 0; i < n; i++) {\n        if (!used[i]) {\n            used[i] = 1; cur.push_back(nums[i]); dfs(); cur.pop_back(); used[i] = 0;\n        }\n    }\n};\ndfs();',
  explain='3! = 6 permutations starting with 1 2 3 and ending with 3 2 1.'),

P('n-queens-count', 'N-Queens Count', 'e08-backtracking-and-bitmasks', 138, 130, ['backtracking', 'bitmask'],
  'Count how many distinct ways exist to place `n` chess queens on an `n x n` board so that no two queens attack each other (no shared row, column, or diagonal).',
  'One integer `n`.',
  'One integer: the number of valid `n`-queen placements.',
  '1 <= n <= 12',
  [('int', 'n')],
  ['4', '1', '2', '3', '5', '8', '10', '12'],
  'n = int(input())\nfull = (1 << n) - 1\ncnt = 0\ndef dfs(cols, d1, d2):\n    global cnt\n    if cols == full:\n        cnt += 1\n        return\n    avail = full & ~(cols | d1 | d2)\n    while avail:\n        bit = avail & -avail\n        avail ^= bit\n        dfs(cols | bit, (d1 | bit) << 1, (d2 | bit) >> 1)\ndfs(0, 0, 0)\nprint(cnt)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst full = (1 << n) - 1;\nlet cnt = 0;\nfunction dfs(cols, d1, d2) {\n  if (cols === full) { cnt++; return; }\n  let avail = full & ~(cols | d1 | d2);\n  while (avail) {\n    const bit = avail & -avail;\n    avail ^= bit;\n    dfs(cols | bit, (d1 | bit) << 1, (d2 | bit) >> 1);\n  }\n}\ndfs(0, 0, 0);\nconsole.log(cnt);\n",
  'int n;\ncin >> n;\nint full = (1 << n) - 1;\nlong long cnt = 0;\nfunction<void(int, int, int)> dfs = [&](int cols, int d1, int d2) {\n    if (cols == full) { cnt++; return; }\n    int avail = full & ~(cols | d1 | d2);\n    while (avail) {\n        int bit = avail & -avail;\n        avail ^= bit;\n        dfs(cols | bit, (d1 | bit) << 1, (d2 | bit) >> 1);\n    }\n};\ndfs(0, 0, 0);\ncout << cnt << "\\n";',
  explain='A 4x4 board has exactly 2 non-attacking queen arrangements.'),

P('combination-sum', 'Combination Sum', 'e08-backtracking-and-bitmasks', 139, 130, ['backtracking'],
  'Given `n` **strictly increasing** distinct positive integers `candidates` and a `target` sum, find all unique combinations (in non-decreasing order) that sum to `target`, where each candidate may be reused **unlimited** times.\n\nPrint every combination on its own line in lexicographical order, or `NONE` if no combination exists.',
  'Line 1: two integers `n` and `target`.\nLine 2: `n` strictly increasing positive integers.',
  'One combination per line in lexicographical order, or `NONE`.',
  '1 <= n <= 20\n1 <= target <= 35\n2 <= candidates[i] <= 35 (or >= 1 with small total solutions)',
  [],
  [
      '4 7\n2 3 6 7',
      '3 8\n2 3 5',
      '2 5\n3 4',
      '1 6\n2',
      '3 6\n2 4 6',
      '4 10\n2 3 5 7',
      '5 12\n3 4 5 7 9',
      '6 25\n3 5 7 9 11 13',
  ],
  'n, target = map(int, input().split())\ncands = list(map(int, input().split()))\nout, cur = [], []\ndef dfs(idx, rem):\n    if rem == 0:\n        out.append(" ".join(map(str, cur)))\n        return\n    for i in range(idx, n):\n        if cands[i] > rem:\n            break\n        cur.append(cands[i])\n        dfs(i, rem - cands[i])\n        cur.pop()\ndfs(0, target)\nprint("\\n".join(out) if out else "NONE")\n',
  JS_IN + "const [n, target] = lines[0].trim().split(/\\s+/).map(Number);\nconst cands = lines[1].trim().split(/\\s+/).map(Number);\nconst out = [], cur = [];\nfunction dfs(idx, rem) {\n  if (rem === 0) { out.push(cur.join(' ')); return; }\n  for (let i = idx; i < n; i++) {\n    if (cands[i] > rem) break;\n    cur.push(cands[i]);\n    dfs(i, rem - cands[i]);\n    cur.pop();\n  }\n}\ndfs(0, target);\nconsole.log(out.length ? out.join('\\n') : 'NONE');\n",
  'long long n, target;\ncin >> n >> target;\nvector<long long> cands(n);\nfor (long long i = 0; i < n; i++) cin >> cands[i];\nvector<long long> cur;\nbool any = false;\nfunction<void(long long, long long)> dfs = [&](long long idx, long long rem) {\n    if (rem == 0) {\n        any = true;\n        for (size_t i = 0; i < cur.size(); i++) {\n            if (i > 0) cout << " ";\n            cout << cur[i];\n        }\n        cout << "\\n";\n        return;\n    }\n    for (long long i = idx; i < n; i++) {\n        if (cands[i] > rem) break;\n        cur.push_back(cands[i]);\n        dfs(i, rem - cands[i]);\n        cur.pop_back();\n    }\n};\ndfs(0, target);\nif (!any) cout << "NONE\\n";',
  explain='From [2, 3, 6, 7], combinations summing to 7 are "2 2 3" and "7".',
  starters_override=override_n_k_list('target', 'candidates')),

P('traveling-salesman-bitmask', 'Traveling Salesman (Bitmask)', 'e08-backtracking-and-bitmasks', 140, 130, ['bitmask', 'dp', 'graphs'],
  'Given `n` cities (`0..n-1`) and an `n x n` distance matrix `cost` (`cost[i][j]` is the cost to travel from `i` to `j`), start at city `0`, visit every other city **exactly once**, and return to city `0`.\n\nCompute the **minimum total tour cost** using bitmask DP.',
  'Line 1: integer `n`.\nNext `n` lines: `n` non-negative integers per line.',
  'One integer: minimum TSP tour cost.',
  '2 <= n <= 15\n0 <= cost[i][j] <= 10^5',
  [],
  [
      '4\n0 10 15 20\n10 0 35 25\n15 35 0 30\n20 25 30 0',
      '2\n0 7\n9 0',
      '3\n0 1 100\n100 0 2\n3 100 0',
      '4\n0 2 9 10\n1 0 6 4\n15 7 0 8\n6 3 12 0',
      '5\n0 3 1 5 8\n3 0 6 7 9\n1 6 0 4 2\n5 7 4 0 3\n8 9 2 3 0',
      '4\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0',
      '3\n0 5 1\n5 0 2\n1 2 0',
      _make_tsp_large(14),
  ],
  'n = int(input())\ncost = [list(map(int, input().split())) for _ in range(n)]\nfull = (1 << n) - 1\nINF = 10**15\ndp = [[INF] * n for _ in range(1 << n)]\ndp[1][0] = 0\nfor mask in range(1, 1 << n):\n    row = dp[mask]\n    for u in range(n):\n        cur = row[u]\n        if cur >= INF:\n            continue\n        rem = full ^ mask\n        while rem:\n            bit = rem & -rem\n            rem ^= bit\n            v = bit.bit_length() - 1\n            nc = cur + cost[u][v]\n            if nc < dp[mask | bit][v]:\n                dp[mask | bit][v] = nc\nans = min(dp[full][u] + cost[u][0] for u in range(1, n))\nprint(ans)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst cost = lines.slice(1, 1 + n).map(function(l) { return l.trim().split(/\\s+/).map(Number); });\nconst full = (1 << n) - 1, INF = 1e15;\nconst dp = Array.from({length: 1 << n}, function() { return new Array(n).fill(INF); });\ndp[1][0] = 0;\nfor (let mask = 1; mask < (1 << n); mask++) {\n  const row = dp[mask];\n  for (let u = 0; u < n; u++) {\n    const cur = row[u];\n    if (cur >= INF) continue;\n    for (let v = 1; v < n; v++) {\n      if (!(mask & (1 << v))) {\n        const nc = cur + cost[u][v];\n        if (nc < dp[mask | (1 << v)][v]) dp[mask | (1 << v)][v] = nc;\n      }\n    }\n  }\n}\nlet ans = INF;\nfor (let u = 1; u < n; u++) ans = Math.min(ans, dp[full][u] + cost[u][0]);\nconsole.log(ans);\n",
  'int n;\ncin >> n;\nvector<vector<long long>> cost(n, vector<long long>(n));\nfor (int i = 0; i < n; i++)\n    for (int j = 0; j < n; j++) cin >> cost[i][j];\nint full = (1 << n) - 1;\nconst long long INF = 1000000000000000LL;\nvector<vector<long long>> dp(1 << n, vector<long long>(n, INF));\ndp[1][0] = 0;\nfor (int mask = 1; mask <= full; mask++) {\n    for (int u = 0; u < n; u++) {\n        if (dp[mask][u] >= INF) continue;\n        for (int v = 1; v < n; v++) {\n            if (!(mask & (1 << v))) {\n                dp[mask | (1 << v)][v] = min(dp[mask | (1 << v)][v], dp[mask][u] + cost[u][v]);\n            }\n        }\n    }\n}\nlong long ans = INF;\nfor (int u = 1; u < n; u++) ans = min(ans, dp[full][u] + cost[u][0]);\ncout << ans << "\\n";',
  explain='Tour 0 -> 1 -> 3 -> 2 -> 0 costs 10 + 25 + 30 + 15 = 80.',
  starters_override={
      'python': 'n = int(input())\ncost = [list(map(int, input().split())) for _ in range(n)]\n\n# Write your code below. Use print(...) to show your answer.\n',
      'javascript': (
          "const fs = require('fs');\n"
          "const lines = fs.readFileSync('/dev/stdin', 'utf8').split('\\n');\n"
          'const n = parseInt(lines[0], 10);\n'
          'const cost = lines.slice(1, 1 + n).map(function(l) { return l.trim().split(/\\s+/).map(Number); });\n\n'
          '// Write your code below. Use console.log(...) to show your answer.\n'
      ),
      'cpp': (
          '#include <iostream>\n#include <vector>\nusing namespace std;\n\n'
          'int main() {\n'
          '    long long n;\n'
          '    cin >> n;\n'
          '    vector<vector<long long>> cost(n, vector<long long>(n));\n'
          '    for (long long i = 0; i < n; i++)\n'
          '        for (long long j = 0; j < n; j++) cin >> cost[i][j];\n\n'
          '    // Write your code below. Use cout << ... << endl; to show your answer.\n\n'
          '    return 0;\n}\n'
      ),
  },
  brute='import itertools\nn = int(input())\ncost = [list(map(int, input().split())) for _ in range(n)]\nbest = 10**15\nfor perm in itertools.permutations(range(1, n)):\n    cur = cost[0][perm[0]] + cost[perm[-1]][0]\n    for i in range(len(perm) - 1):\n        cur += cost[perm[i]][perm[i + 1]]\n    if cur < best:\n        best = cur\nprint(best)\n'),

# ---------------------------------------------------------------- E9: heaps, intervals, windows (130 XP)
P('kth-largest-element', 'K-th Largest Element', 'e09-heaps-and-intervals', 141, 130, ['heap', 'arrays', 'sorting'],
  'Given `n` integers and an integer `k` (`1 <= k <= n`), find the **`k`-th largest** element in sorted descending order (counting duplicates).',
  'Line 1: two integers `n` and `k`.\nLine 2: `n` integers.',
  'One integer: the `k`-th largest value.',
  '1 <= k <= n <= 5 * 10^4\n-10^9 <= nums[i] <= 10^9',
  [],
  [
      '6 2\n3 2 1 5 6 4',
      '9 4\n3 2 3 1 2 4 5 5 6',
      '1 1\n-7',
      '5 5\n10 20 30 40 50',
      '5 1\n-5 -2 -9 -1 -4',
      '4 2\n7 7 7 7',
      '6 3\n-100 50 0 25 -50 10',
      f'{len(_large_kadane)} 500\n' + ' '.join(str(x) for x in _large_kadane),
  ],
  'import heapq\nn, k = map(int, input().split())\nnums = list(map(int, input().split()))\nh = nums[:k]\nheapq.heapify(h)\nfor x in nums[k:]:\n    if x > h[0]:\n        heapq.heapreplace(h, x)\nprint(h[0])\n',
  JS_IN + "const [n, k] = lines[0].trim().split(/\\s+/).map(Number);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nconst h = [];\nfunction push(x) {\n  h.push(x);\n  let i = h.length - 1;\n  while (i > 0) {\n    const p = (i - 1) >> 1;\n    if (h[p] <= h[i]) break;\n    const t = h[p]; h[p] = h[i]; h[i] = t;\n    i = p;\n  }\n}\nfunction replaceTop(x) {\n  h[0] = x;\n  let i = 0, len = h.length;\n  while (true) {\n    let l = 2 * i + 1, r = 2 * i + 2, s = i;\n    if (l < len && h[l] < h[s]) s = l;\n    if (r < len && h[r] < h[s]) s = r;\n    if (s === i) break;\n    const t = h[i]; h[i] = h[s]; h[s] = t;\n    i = s;\n  }\n}\nfor (let i = 0; i < k; i++) push(nums[i]);\nfor (let i = k; i < n; i++) if (nums[i] > h[0]) replaceTop(nums[i]);\nconsole.log(h[0]);\n",
  'long long n, k;\ncin >> n >> k;\npriority_queue<long long, vector<long long>, greater<long long>> pq;\nfor (long long i = 0; i < n; i++) {\n    long long x; cin >> x;\n    if ((long long)pq.size() < k) pq.push(x);\n    else if (x > pq.top()) { pq.pop(); pq.push(x); }\n}\ncout << pq.top() << "\\n";',
  explain='Sorted descending [6, 5, 4, 3, 2, 1]: 2nd largest is 5.',
  starters_override=override_n_k_list('k', 'nums')),

P('merge-intervals', 'Merge Intervals', 'e09-heaps-and-intervals', 142, 130, ['intervals', 'sorting'],
  'Given `n` closed intervals `[start, end]`, merge all overlapping or touching intervals (`next.start <= cur.end`) and print the resulting disjoint intervals sorted by `start`, one per line as `start end`.',
  'Line 1: integer `n`.\nNext `n` lines: two integers `start` and `end`.',
  'Each merged interval on its own line as `start end`.',
  '1 <= n <= 10^4\n-10^9 <= start <= end <= 10^9',
  [],
  [
      '4\n1 3\n2 6\n8 10\n15 18',
      '2\n1 4\n4 5',
      '1\n-5 5',
      '3\n6 8\n1 9\n2 4',
      '4\n5 5\n1 2\n2 2\n1 3',
      '3\n10 20\n1 2\n3 4',
      '4\n-10 -5\n-6 0\n1 3\n2 4',
      _make_intervals_large(8000),
  ],
  'import sys\nlines = sys.stdin.read().splitlines()\nn = int(lines[0])\nivals = [tuple(map(int, lines[i].split())) for i in range(1, n + 1)]\nivals.sort()\nmerged = []\nfor s, e in ivals:\n    if not merged or s > merged[-1][1]:\n        merged.append([s, e])\n    elif e > merged[-1][1]:\n        merged[-1][1] = e\nprint("\\n".join(f"{s} {e}" for s, e in merged))\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst ivals = [];\nfor (let i = 1; i <= n; i++) {\n  const p = lines[i].trim().split(/\\s+/).map(Number);\n  ivals.push([p[0], p[1]]);\n}\nivals.sort(function(a, b) { return a[0] !== b[0] ? a[0] - b[0] : a[1] - b[1]; });\nconst merged = [];\nfor (let i = 0; i < n; i++) {\n  const s = ivals[i][0], e = ivals[i][1];\n  if (merged.length === 0 || s > merged[merged.length - 1][1]) merged.push([s, e]);\n  else if (e > merged[merged.length - 1][1]) merged[merged.length - 1][1] = e;\n}\nconsole.log(merged.map(function(m) { return m[0] + ' ' + m[1]; }).join('\\n'));\n",
  'long long n;\ncin >> n;\nvector<pair<long long, long long>> ivals(n);\nfor (long long i = 0; i < n; i++) cin >> ivals[i].first >> ivals[i].second;\nsort(ivals.begin(), ivals.end());\nvector<pair<long long, long long>> merged;\nfor (const auto& iv : ivals) {\n    if (merged.empty() || iv.first > merged.back().second) merged.push_back(iv);\n    else merged.back().second = max(merged.back().second, iv.second);\n}\nfor (const auto& iv : merged) cout << iv.first << " " << iv.second << "\\n";',
  explain='[1,3] and [2,6] merge into [1,6].',
  starters_override=override_pair_lines('n', 'intervals')),

P('meeting-rooms-ii', 'Meeting Rooms II', 'e09-heaps-and-intervals', 143, 130, ['intervals', 'heap', 'sorting'],
  'Given `n` meeting intervals `[start, end)` (half-open, so a meeting ending at `t` does not conflict with one starting at `t`), find the **minimum number of conference rooms** needed so all meetings can take place.',
  'Line 1: integer `n`.\nNext `n` lines: two integers `start` and `end`.',
  'One integer: the minimum number of rooms required.',
  '1 <= n <= 10^4\n0 <= start < end <= 10^9',
  [],
  [
      '3\n0 30\n5 10\n15 20',
      '2\n7 10\n2 4',
      '3\n1 5\n5 10\n10 15',
      '1\n0 100',
      '4\n1 10\n2 7\n3 19\n8 12',
      '5\n0 5\n0 5\n0 5\n5 10\n5 10',
      '4\n1 4\n2 5\n3 6\n4 7',
      _make_intervals_large(8000),
  ],
  'import sys, heapq\nlines = sys.stdin.read().splitlines()\nn = int(lines[0])\nmt = [tuple(map(int, lines[i].split())) for i in range(1, n + 1)]\nmt.sort()\nheap = []\nfor s, e in mt:\n    if heap and heap[0] <= s:\n        heapq.heapreplace(heap, e)\n    else:\n        heapq.heappush(heap, e)\nprint(len(heap))\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst mt = [];\nfor (let i = 1; i <= n; i++) {\n  const p = lines[i].trim().split(/\\s+/).map(Number);\n  mt.push([p[0], p[1]]);\n}\nmt.sort(function(a, b) { return a[0] !== b[0] ? a[0] - b[0] : a[1] - b[1]; });\nconst h = [];\nfunction push(x) {\n  h.push(x);\n  let i = h.length - 1;\n  while (i > 0) {\n    const p = (i - 1) >> 1;\n    if (h[p] <= h[i]) break;\n    const t = h[p]; h[p] = h[i]; h[i] = t;\n    i = p;\n  }\n}\nfunction replaceTop(x) {\n  h[0] = x;\n  let i = 0, len = h.length;\n  while (true) {\n    let l = 2 * i + 1, r = 2 * i + 2, s = i;\n    if (l < len && h[l] < h[s]) s = l;\n    if (r < len && h[r] < h[s]) s = r;\n    if (s === i) break;\n    const t = h[i]; h[i] = h[s]; h[s] = t;\n    i = s;\n  }\n}\nfor (let i = 0; i < n; i++) {\n  if (h.length > 0 && h[0] <= mt[i][0]) replaceTop(mt[i][1]);\n  else push(mt[i][1]);\n}\nconsole.log(h.length);\n",
  'long long n;\ncin >> n;\nvector<pair<long long, long long>> mt(n);\nfor (long long i = 0; i < n; i++) cin >> mt[i].first >> mt[i].second;\nsort(mt.begin(), mt.end());\npriority_queue<long long, vector<long long>, greater<long long>> pq;\nfor (const auto& m : mt) {\n    if (!pq.empty() && pq.top() <= m.first) pq.pop();\n    pq.push(m.second);\n}\ncout << pq.size() << "\\n";',
  explain='[0,30] overlaps both [5,10] and [15,20], while [5,10] and [15,20] share room 2 -> 2 rooms.',
  starters_override=override_pair_lines('n', 'meetings')),

P('sliding-window-maximum', 'Sliding Window Maximum', 'e09-heaps-and-intervals', 144, 130, ['sliding-window', 'queue'],
  'Given `n` integers and window size `k`, slide a window of width `k` from left to right and output the **maximum element** in every window using a monotonic deque in `O(n)` time.',
  'Line 1: two integers `n` and `k`.\nLine 2: `n` integers.',
  'One line with `n - k + 1` space-separated window maxima.',
  '1 <= k <= n <= 5 * 10^4\n-10^9 <= nums[i] <= 10^9',
  [],
  [
      '8 3\n1 3 -1 -3 5 3 6 7',
      '1 1\n5',
      '5 5\n4 -2 7 1 0',
      '5 1\n9 -1 4 0 2',
      '6 2\n6 5 4 3 2 1',
      '5 3\n2 2 2 2 2',
      '6 3\n-5 -2 -8 -1 -4 -3',
      _large_window,
  ],
  'from collections import deque\nn, k = map(int, input().split())\nnums = list(map(int, input().split()))\ndq = deque()\nout = []\nfor i, x in enumerate(nums):\n    while dq and dq[0] <= i - k:\n        dq.popleft()\n    while dq and nums[dq[-1]] <= x:\n        dq.pop()\n    dq.append(i)\n    if i >= k - 1:\n        out.append(nums[dq[0]])\nprint(*out)\n',
  JS_IN + "const [n, k] = lines[0].trim().split(/\\s+/).map(Number);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nconst dq = [];\nlet head = 0;\nconst out = [];\nfor (let i = 0; i < n; i++) {\n  while (head < dq.length && dq[head] <= i - k) head++;\n  while (head < dq.length && nums[dq[dq.length - 1]] <= nums[i]) dq.pop();\n  dq.push(i);\n  if (i >= k - 1) out.push(nums[dq[head]]);\n}\nconsole.log(out.join(' '));\n",
  'long long n, k;\ncin >> n >> k;\nvector<long long> nums(n);\nfor (long long i = 0; i < n; i++) cin >> nums[i];\ndeque<long long> dq;\nvector<long long> out;\nout.reserve(n - k + 1);\nfor (long long i = 0; i < n; i++) {\n    while (!dq.empty() && dq.front() <= i - k) dq.pop_front();\n    while (!dq.empty() && nums[dq.back()] <= nums[i]) dq.pop_back();\n    dq.push_back(i);\n    if (i >= k - 1) out.push_back(nums[dq.front()]);\n}\nfor (size_t i = 0; i < out.size(); i++) {\n    if (i > 0) cout << " ";\n    cout << out[i];\n}\ncout << "\\n";',
  explain='Windows of length 3 have maxima 3, 3, 5, 5, 6, 7.',
  starters_override=override_n_k_list('k', 'nums'),
  brute='n, k = map(int, input().split())\nnums = list(map(int, input().split()))\nout = []\nfor i in range(n - k + 1):\n    m = nums[i]\n    for j in range(i + 1, i + k):\n        if nums[j] > m:\n            m = nums[j]\n    out.append(str(m))\nprint(" ".join(out))\n'),

P('running-median', 'Running Median', 'e09-heaps-and-intervals', 145, 130, ['heap', 'arrays'],
  'Read a stream of `n` integers one by one. After reading each integer `nums[i]`, print the **median of the elements seen so far** formatted to **1 decimal place** (for example `5.0` or `4.5`).',
  'Line 1: integer `n`.\nLine 2: `n` integers.',
  '`n` lines, where line `i + 1` is the running median after `i + 1` elements formatted with 1 decimal place.',
  '1 <= n <= 10^4\n-10^6 <= nums[i] <= 10^6',
  [('intlist', ['n', 'nums'])],
  [
      '5\n5 15 1 3 8',
      '4\n-1 1 -2 2',
      '1\n42',
      '4\n2 2 2 2',
      '6\n10 9 8 7 6 5',
      '5\n-10 -5 0 5 10',
      '4\n1 2 3 4',
      _fmt_arr(_rand_ints(5000, -100000, 100000)),
  ],
  'import heapq\nn = int(input())\nnums = list(map(int, input().split()))\nlo, hi = [], []\nout = []\nfor x in nums:\n    heapq.heappush(lo, -x)\n    heapq.heappush(hi, -heapq.heappop(lo))\n    if len(hi) > len(lo):\n        heapq.heappush(lo, -heapq.heappop(hi))\n    if len(lo) > len(hi):\n        med = float(-lo[0])\n    else:\n        med = (-lo[0] + hi[0]) / 2.0\n    if med == 0:\n        med = 0.0\n    out.append(f"{med:.1f}")\nprint("\\n".join(out))\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nconst lo = [], hi = [];\nfunction pushHeap(h, val, cmp) {\n  h.push(val); let i = h.length - 1;\n  while (i > 0) {\n    const p = (i - 1) >> 1;\n    if (cmp(h[p], h[i]) <= 0) break;\n    const t = h[p]; h[p] = h[i]; h[i] = t; i = p;\n  }\n}\nfunction popHeap(h, cmp) {\n  const top = h[0], last = h.pop();\n  if (h.length > 0) {\n    h[0] = last; let i = 0, len = h.length;\n    while (true) {\n      let l = 2 * i + 1, r = 2 * i + 2, s = i;\n      if (l < len && cmp(h[l], h[s]) < 0) s = l;\n      if (r < len && cmp(h[r], h[s]) < 0) s = r;\n      if (s === i) break;\n      const t = h[i]; h[i] = h[s]; h[s] = t; i = s;\n    }\n  }\n  return top;\n}\nconst minCmp = function(a, b) { return a - b; };\nconst maxCmp = function(a, b) { return b - a; };\nconst out = [];\nfor (let i = 0; i < n; i++) {\n  pushHeap(lo, nums[i], maxCmp);\n  pushHeap(hi, popHeap(lo, maxCmp), minCmp);\n  if (hi.length > lo.length) pushHeap(lo, popHeap(hi, minCmp), maxCmp);\n  let med = lo.length > hi.length ? lo[0] : (lo[0] + hi[0]) / 2;\n  if (med === 0) med = 0;\n  out.push(med.toFixed(1));\n}\nconsole.log(out.join('\\n'));\n",
  'long long n;\ncin >> n;\npriority_queue<long long> lo;\npriority_queue<long long, vector<long long>, greater<long long>> hi;\ncout << fixed << setprecision(1);\nfor (long long i = 0; i < n; i++) {\n    long long x; cin >> x;\n    lo.push(x);\n    hi.push(lo.top()); lo.pop();\n    if (hi.size() > lo.size()) { lo.push(hi.top()); hi.pop(); }\n    double med = (lo.size() > hi.size()) ? (double)lo.top() : (lo.top() + hi.top()) / 2.0;\n    if (med == 0.0) med = 0.0;\n    cout << med << "\\n";\n}',
  explain='Stream prefixes: [5]->5.0, [5,15]->10.0, [1,5,15]->5.0, [1,3,5,15]->4.0, [1,3,5,8,15]->5.0.'),

# ---------------------------------------------------------------- E10: advanced strings and structures (150 XP)
P('kmp-pattern-search', 'KMP Pattern Search', 'e10-advanced-strings-and-structures', 146, 150, ['strings', 'kmp'],
  'Given a text `s` and a pattern `p`, find **all 0-based starting indices** where `p` occurs in `s` (including overlapping matches) in `O(len(s) + len(p))` time using the Knuth-Morris-Pratt (KMP) prefix function.\n\nIf `p` does not occur in `s`, print `-1`.',
  'Line 1: text string `s`.\nLine 2: pattern string `p`.',
  'Space-separated 0-based match indices in ascending order, or `-1`.',
  '1 <= len(s) <= 50000\n1 <= len(p) <= 10000',
  [('line', 's'), ('line', 'p')],
  [
      'ababcabcabababd\nababd',
      'aaaaa\naa',
      'hello\nworld',
      'abc\nabcdef',
      'abababa\naba',
      'x\nx',
      'mississippi\nissi',
      ('a' * 40000) + '\n' + ('a' * 4999) + 'b',
  ],
  's = input().strip()\np = input().strip()\nn, m = len(s), len(p)\nlps = [0] * m\nj = 0\nfor i in range(1, m):\n    while j > 0 and p[i] != p[j]:\n        j = lps[j - 1]\n    if p[i] == p[j]:\n        j += 1\n    lps[i] = j\nans = []\nj = 0\nfor i in range(n):\n    while j > 0 and s[i] != p[j]:\n        j = lps[j - 1]\n    if s[i] == p[j]:\n        j += 1\n    if j == m:\n        ans.append(i - m + 1)\n        j = lps[j - 1]\nprint(" ".join(map(str, ans)) if ans else -1)\n',
  JS_IN + "const s = lines[0].trim(), p = lines[1].trim();\nconst n = s.length, m = p.length;\nconst lps = new Array(m).fill(0);\nfor (let i = 1, j = 0; i < m; i++) {\n  while (j > 0 && p[i] !== p[j]) j = lps[j - 1];\n  if (p[i] === p[j]) j++;\n  lps[i] = j;\n}\nconst ans = [];\nfor (let i = 0, j = 0; i < n; i++) {\n  while (j > 0 && s[i] !== p[j]) j = lps[j - 1];\n  if (s[i] === p[j]) j++;\n  if (j === m) { ans.push(i - m + 1); j = lps[j - 1]; }\n}\nconsole.log(ans.length ? ans.join(' ') : -1);\n",
  'string s, p;\ncin >> s >> p;\nsize_t n = s.size(), m = p.size();\nvector<size_t> lps(m, 0);\nfor (size_t i = 1, j = 0; i < m; i++) {\n    while (j > 0 && p[i] != p[j]) j = lps[j - 1];\n    if (p[i] == p[j]) j++;\n    lps[i] = j;\n}\nvector<size_t> ans;\nfor (size_t i = 0, j = 0; i < n; i++) {\n    while (j > 0 && s[i] != p[j]) j = lps[j - 1];\n    if (s[i] == p[j]) j++;\n    if (j == m) { ans.push_back(i - m + 1); j = lps[j - 1]; }\n}\nif (ans.empty()) cout << -1 << "\\n";\nelse {\n    for (size_t i = 0; i < ans.size(); i++) {\n        if (i > 0) cout << " ";\n        cout << ans[i];\n    }\n    cout << "\\n";\n}',
  explain='Pattern "ababd" matches starting at 0-based index 10.',
  brute='s = input().strip()\np = input().strip()\nn, m = len(s), len(p)\nans = []\nfor i in range(n - m + 1):\n    ok = True\n    for j in range(m):\n        if s[i + j] != p[j]:\n            ok = False\n            break\n    if ok:\n        ans.append(str(i))\nprint(" ".join(ans) if ans else -1)\n'),

P('longest-palindromic-substring', 'Longest Palindromic Substring', 'e10-advanced-strings-and-structures', 147, 150, ['strings', 'dp'],
  'Given a non-empty word `s`, find its **longest palindromic substring**. If multiple palindromic substrings share the maximum length, print the **earliest** (leftmost starting index) one.',
  'One line containing word `s`.',
  'One line: the longest palindromic substring (leftmost on ties).',
  '1 <= len(s) <= 2000',
  [('line', 's')],
  [
      'babad',
      'cbbd',
      'a',
      'racecar',
      'abcdef',
      'abacdfgdcaba',
      'forgeeksskeegfor',
      'ab' * 400 + 'xyzzyx' + 'cd' * 400,
  ],
  's = input().strip()\nn = len(s)\nbest_l, best_len = 0, 1\ndef expand(l, r):\n    nonlocal_l = l\n    while l >= 0 and r < n and s[l] == s[r]:\n        l -= 1\n        r += 1\n    return l + 1, r - l - 1\nfor i in range(n):\n    for l0, r0 in ((i, i), (i, i + 1)):\n        l, ln = expand(l0, r0)\n        if ln > best_len or (ln == best_len and l < best_l):\n            best_l, best_len = l, ln\nprint(s[best_l:best_l + best_len])\n',
  JS_IN + "const s = lines[0].trim();\nconst n = s.length;\nlet bestL = 0, bestLen = 1;\nfunction expand(l, r) {\n  while (l >= 0 && r < n && s[l] === s[r]) { l--; r++; }\n  const nl = l + 1, ln = r - l - 1;\n  if (ln > bestLen || (ln === bestLen && nl < bestL)) { bestL = nl; bestLen = ln; }\n}\nfor (let i = 0; i < n; i++) { expand(i, i); expand(i, i + 1); }\nconsole.log(s.slice(bestL, bestL + bestLen));\n",
  'string s;\ncin >> s;\nint n = (int)s.size();\nint bestL = 0, bestLen = 1;\nauto expand = [&](int l, int r) {\n    while (l >= 0 && r < n && s[l] == s[r]) { l--; r++; }\n    int nl = l + 1, ln = r - l - 1;\n    if (ln > bestLen || (ln == bestLen && nl < bestL)) { bestL = nl; bestLen = ln; }\n};\nfor (int i = 0; i < n; i++) { expand(i, i); expand(i, i + 1); }\ncout << s.substr(bestL, bestLen) << "\\n";',
  explain='Both "bab" and "aba" have length 3; "bab" starts earliest (index 0).'),

P('prefix-count-trie', 'Prefix Count with a Trie', 'e10-advanced-strings-and-structures', 148, 150, ['trie', 'strings'],
  'Build a **Trie** from `n` lowercase words (duplicates allowed: inserting the same word multiple times increases counts by 1 each time). Then answer `q` queries: given a prefix `pref`, print how many inserted words start with `pref`.',
  'Line 1: two integers `n` and `q`.\nNext `n` lines: one word per line.\nNext `q` lines: one prefix per line.',
  '`q` lines, each containing the count for that prefix.',
  '1 <= n, q <= 5000\n1 <= word/prefix length <= 50',
  [],
  [
      '5 3\napple\napp\napplication\napt\nbanana\napp\nap\ncat',
      '3 2\ndog\ndog\ndoor\ndo\ndog',
      '1 1\nz\nz',
      '4 3\na\nab\nabc\nabcd\na\nabc\nabcde',
      '2 2\nhello\nworld\nh\nwor',
      '4 2\ncar\ncard\ncare\ncareer\ncar\ncare',
      '3 2\nfoo\nbar\nbaz\nba\nx',
      _make_trie_large(),
  ],
  'import sys\nlines = sys.stdin.read().splitlines()\nn, q = map(int, lines[0].split())\nroot = {}\nfor i in range(1, 1 + n):\n    node = root\n    for ch in lines[i].strip():\n        nxt = node.get(ch)\n        if nxt is None:\n            nxt = {"#": 0}\n            node[ch] = nxt\n        nxt["#"] += 1\n        node = nxt\nout = []\nfor i in range(1 + n, 1 + n + q):\n    node = root\n    ok = True\n    for ch in lines[i].strip():\n        node = node.get(ch)\n        if node is None:\n            ok = False\n            break\n    out.append(str(node["#"] if ok else 0))\nprint("\\n".join(out))\n',
  JS_IN + "const [n, q] = lines[0].trim().split(/\\s+/).map(Number);\nconst root = Object.create(null);\nfor (let i = 1; i <= n; i++) {\n  const w = lines[i].trim();\n  let node = root;\n  for (let j = 0; j < w.length; j++) {\n    const ch = w[j];\n    if (!node[ch]) node[ch] = { cnt: 0, next: Object.create(null) };\n    node[ch].cnt++;\n    node = node[ch].next;\n  }\n}\nconst out = [];\nfor (let i = 1 + n; i <= n + q; i++) {\n  const p = lines[i].trim();\n  let node = root, res = 0;\n  for (let j = 0; j < p.length; j++) {\n    const entry = node[p[j]];\n    if (!entry) { res = 0; break; }\n    if (j === p.length - 1) res = entry.cnt;\n    node = entry.next;\n  }\n  out.push(res);\n}\nconsole.log(out.join('\\n'));\n",
  'struct Node { int nxt[26]; long long cnt; Node() { fill(nxt, nxt + 26, -1); cnt = 0; } };\n' if False else 'long long n, q;\ncin >> n >> q;\nvector<vector<int>> nxt(1, vector<int>(26, -1));\nvector<long long> cnt(1, 0);\nfor (long long i = 0; i < n; i++) {\n    string w; cin >> w;\n    int u = 0;\n    for (char ch : w) {\n        int c = ch - \'a\';\n        if (nxt[u][c] == -1) {\n            nxt[u][c] = (int)nxt.size();\n            nxt.emplace_back(26, -1);\n            cnt.push_back(0);\n        }\n        u = nxt[u][c];\n        cnt[u]++;\n    }\n}\nfor (long long i = 0; i < q; i++) {\n    string p; cin >> p;\n    int u = 0; long long ans = 0;\n    bool ok = true;\n    for (char ch : p) {\n        int c = ch - \'a\';\n        if (nxt[u][c] == -1) { ok = false; break; }\n        u = nxt[u][c];\n        ans = cnt[u];\n    }\n    cout << (ok ? ans : 0) << "\\n";\n}',
  explain='"app" matches apple, app, and application -> 3.',
  starters_override=override_trie()),

P('fenwick-tree-range-sum', 'Fenwick Tree Range Sum', 'e10-advanced-strings-and-structures', 149, 150, ['fenwick-tree', 'arrays'],
  'Maintain an array of `n` integers (1-indexed from `1` to `n`) under `q` point-update and range-sum queries using a **Fenwick Tree (Binary Indexed Tree)**:\n- `ADD idx val`: add `val` to element `idx`\n- `SUM l r`: print the sum `a[l] + a[l + 1] + ... + a[r]`',
  'Line 1: two integers `n` and `q`.\nLine 2: `n` initial integers.\nNext `q` lines: either `ADD idx val` or `SUM l r`.',
  'One line per `SUM` query.',
  '1 <= n, q <= 2 * 10^4\n1 <= idx <= n\n1 <= l <= r <= n\n-10^6 <= a[i], val <= 10^6',
  [],
  [
      '5 4\n1 2 3 4 5\nSUM 2 4\nADD 3 10\nSUM 1 5\nSUM 3 3',
      '1 3\n10\nSUM 1 1\nADD 1 -15\nSUM 1 1',
      '4 3\n-5 5 -5 5\nSUM 1 4\nADD 2 10\nSUM 1 4',
      '3 3\n0 0 0\nADD 1 7\nADD 3 -2\nSUM 1 3',
      '4 4\n10 20 30 40\nADD 1 5\nADD 4 -10\nSUM 1 2\nSUM 3 4',
      '2 3\n100 -50\nSUM 1 2\nADD 2 50\nSUM 2 2',
      '5 3\n-1 -2 -3 -4 -5\nSUM 2 5\nADD 5 20\nSUM 4 5',
      _make_fenwick_large(),
  ],
  'import sys\nlines = sys.stdin.read().splitlines()\nn, q = map(int, lines[0].split())\nnums = list(map(int, lines[1].split()))\nbit = [0] * (n + 1)\nfor i, v in enumerate(nums, 1):\n    bit[i] += v\n    j = i + (i & -i)\n    if j <= n:\n        bit[j] += bit[i]\ndef add(i, val):\n    while i <= n:\n        bit[i] += val\n        i += i & -i\ndef prefix(i):\n    s = 0\n    while i > 0:\n        s += bit[i]\n        i -= i & -i\n    return s\nout = []\nfor k in range(2, 2 + q):\n    parts = lines[k].split()\n    if parts[0] == "ADD":\n        add(int(parts[1]), int(parts[2]))\n    else:\n        l, r = int(parts[1]), int(parts[2])\n        out.append(str(prefix(r) - prefix(l - 1)))\nprint("\\n".join(out))\n',
  JS_IN + "const [n, q] = lines[0].trim().split(/\\s+/).map(Number);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nconst bit = new Array(n + 1).fill(0);\nfor (let i = 1; i <= n; i++) {\n  bit[i] += nums[i - 1];\n  const j = i + (i & -i);\n  if (j <= n) bit[j] += bit[i];\n}\nfunction add(i, v) { while (i <= n) { bit[i] += v; i += i & -i; } }\nfunction pref(i) { let s = 0; while (i > 0) { s += bit[i]; i -= i & -i; } return s; }\nconst out = [];\nfor (let k = 2; k < 2 + q; k++) {\n  const parts = lines[k].trim().split(/\\s+/);\n  if (parts[0] === 'ADD') add(Number(parts[1]), Number(parts[2]));\n  else out.push(pref(Number(parts[2])) - pref(Number(parts[1]) - 1));\n}\nconsole.log(out.join('\\n'));\n",
  'long long n, q;\ncin >> n >> q;\nvector<long long> bit(n + 1, 0);\nfor (long long i = 1; i <= n; i++) {\n    long long x; cin >> x;\n    bit[i] += x;\n    long long j = i + (i & -i);\n    if (j <= n) bit[j] += bit[i];\n}\nauto add = [&](long long i, long long v) { for (; i <= n; i += i & -i) bit[i] += v; };\nauto pref = [&](long long i) { long long s = 0; for (; i > 0; i -= i & -i) s += bit[i]; return s; };\nfor (long long k = 0; k < q; k++) {\n    string cmd; long long a, b; cin >> cmd >> a >> b;\n    if (cmd == "ADD") add(a, b);\n    else cout << (pref(b) - pref(a - 1)) << "\\n";\n}',
  explain='Initial [1,2,3,4,5]: SUM 2 4 = 9; after ADD 3 10 -> [1,2,13,4,5], SUM 1 5 = 25, SUM 3 3 = 13.',
  starters_override=override_fenwick(),
  brute='import sys\nlines = sys.stdin.read().splitlines()\nn, q = map(int, lines[0].split())\nnums = list(map(int, lines[1].split()))\nfor k in range(2, 2 + q):\n    cmd, a, b = lines[k].split()\n    if cmd == "ADD":\n        nums[int(a) - 1] += int(b)\n    else:\n        l, r = int(a), int(b)\n        s = 0\n        for i in range(l - 1, r):\n            s += nums[i]\n        print(s)\n'),

P('trapping-rain-water', 'Trapping Rain Water', 'e10-advanced-strings-and-structures', 150, 150, ['two-pointers', 'stack', 'arrays'],
  'Given `n` non-negative integers representing an elevation map where each bar has width `1`, compute how many units of **rain water** can be trapped between the bars after raining.',
  'Line 1: integer `n`.\nLine 2: `n` non-negative integers.',
  'One integer: total units of trapped rain water.',
  '1 <= n <= 2 * 10^4\n0 <= height[i] <= 10^6',
  [('intlist', ['n', 'height'])],
  [
      '12\n0 1 0 2 1 0 1 3 2 1 2 1',
      '6\n4 2 0 3 2 5',
      '1\n10',
      '2\n5 8',
      '5\n1 2 3 4 5',
      '5\n5 4 3 2 1',
      '4\n0 0 0 0',
      _fmt_arr(_large_rain),
  ],
  'n = int(input())\nh = list(map(int, input().split()))\nl, r = 0, n - 1\nl_max = r_max = water = 0\nwhile l < r:\n    if h[l] <= h[r]:\n        if h[l] >= l_max: l_max = h[l]\n        else: water += l_max - h[l]\n        l += 1\n    else:\n        if h[r] >= r_max: r_max = h[r]\n        else: water += r_max - h[r]\n        r -= 1\nprint(water)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst h = lines[1].trim().split(/\\s+/).map(Number);\nlet l = 0, r = n - 1, lMax = 0, rMax = 0, water = 0;\nwhile (l < r) {\n  if (h[l] <= h[r]) {\n    if (h[l] >= lMax) lMax = h[l]; else water += lMax - h[l];\n    l++;\n  } else {\n    if (h[r] >= rMax) rMax = h[r]; else water += rMax - h[r];\n    r--;\n  }\n}\nconsole.log(water);\n",
  'long long n;\ncin >> n;\nvector<long long> h(n);\nfor (long long i = 0; i < n; i++) cin >> h[i];\nlong long l = 0, r = n - 1, lMax = 0, rMax = 0, water = 0;\nwhile (l < r) {\n    if (h[l] <= h[r]) {\n        if (h[l] >= lMax) lMax = h[l]; else water += lMax - h[l];\n        l++;\n    } else {\n        if (h[r] >= rMax) rMax = h[r]; else water += rMax - h[r];\n        r--;\n    }\n}\ncout << water << "\\n";',
  explain='Water pools to 1 + 1 + 2 + 1 + 1 = 6 units across the valleys.',
  brute='n = int(input())\nh = list(map(int, input().split()))\nwater = 0\nfor i in range(n):\n    lm = 0\n    for j in range(i + 1):\n        if h[j] > lm: lm = h[j]\n    rm = 0\n    for j in range(i, n):\n        if h[j] > rm: rm = h[j]\n    water += (lm if lm < rm else rm) - h[i]\nprint(water)\n'),
]
