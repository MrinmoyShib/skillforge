"""Batch 03: Intermediate, tier 3 (chapters I1 to I5), 25 challenges."""
import random

BATCH = 'batch03'

JS_IN = "const lines = require('fs').readFileSync('/dev/stdin', 'utf8').split('\\n');\n"
CPP_H = (
    '#include <iostream>\n#include <string>\n#include <vector>\n'
    '#include <algorithm>\n#include <iomanip>\n#include <sstream>\n'
    '#include <unordered_map>\n#include <unordered_set>\n#include <cctype>\n'
    'using namespace std;\n\n'
)


def cpp(body):
    return (
        CPP_H
        + 'int main() {\n'
        + ''.join('    ' + l + '\n' for l in body.strip('\n').split('\n'))
        + '    return 0;\n}\n'
    )


def override_n_target_list(target_name='target', list_name='nums'):
    return {
        'python': (
            f'n, {target_name} = map(int, input().split())\n'
            f'{list_name} = list(map(int, input().split()))\n\n'
            '# Write your code below. Use print(...) to show your answer.\n'
        ),
        'javascript': (
            "const fs = require('fs');\n"
            "const lines = fs.readFileSync('/dev/stdin', 'utf8').split('\\n');\n"
            f"const [n, {target_name}] = lines[0].trim().split(/\\s+/).map(Number);\n"
            f"const {list_name} = (lines[1] || '').trim().split(/\\s+/).filter(Boolean).map(Number);\n\n"
            '// Write your code below. Use console.log(...) to show your answer.\n'
        ),
        'cpp': (
            '#include <iostream>\n#include <vector>\nusing namespace std;\n\n'
            'int main() {\n'
            f'    long long n, {target_name};\n'
            f'    cin >> n >> {target_name};\n'
            f'    vector<long long> {list_name}(n);\n'
            f'    for (long long i = 0; i < n; i++) cin >> {list_name}[i];\n\n'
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
        tier=3,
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


_rng = random.Random(202603)


def _rand_ints(n, lo=-1000, hi=1000):
    return [_rng.randint(lo, hi) for _ in range(n)]


def _fmt_arr(arr):
    return f'{len(arr)}\n' + ' '.join(str(x) for x in arr)


def _fmt_n_target(arr, target):
    return f'{len(arr)} {target}\n' + ' '.join(str(x) for x in arr)


_large_search = _rand_ints(4000, -5000, 5000)
_large_search[3456] = 987654
_large_sorted_distinct = sorted(set(_rand_ints(4500, -20000, 20000)))
_large_sorted_dups = sorted(_rand_ints(4000, -300, 300))
_large_sort = _rand_ints(4000, -100000, 100000)
_large_bubble = _rand_ints(800, -5000, 5000)
_large_merge_a = sorted(_rand_ints(2500, -10000, 10000))
_large_merge_b = sorted(_rand_ints(2500, -10000, 10000))
_large_words = ' '.join(
    ''.join(_rng.choice('abcdefghijklmnopqrstuvwxyz') for _ in range(_rng.randint(2, 14)))
    for _ in range(1500)
)
_large_s_chars = ''.join(_rng.choice('abcdef') for _ in range(5000))
_large_heights = [_rng.randint(0, 10000) for _ in range(4000)]
_large_zeroes = [0 if _rng.random() < 0.35 else _rng.randint(-500, 500) for _ in range(4000)]

PROBLEMS = [
# ---------------------------------------------------------------- I1: searching (30 XP)
P('linear-search', 'Linear Search', 'i01-searching', 51, 30, ['arrays', 'searching'],
  'Given an array of `n` integers and a target integer `x`, find the **first 0-based index** where `x` appears. If `x` does not appear in the array, print `-1`.',
  'Line 1: two integers `n` and `x`.\nLine 2: `n` space-separated integers.',
  'One integer: the first 0-based index of `x`, or `-1`.',
  '1 <= n <= 10^4\n-10^9 <= nums[i], x <= 10^9',
  [],
  [
      '5 7\n3 7 2 7 9',
      '4 10\n1 -5 8 2',
      '1 42\n42',
      '1 0\n-5',
      '6 -3\n-3 0 -3 4 -3 1',
      _fmt_n_target(_large_search, 987654),
  ],
  'n, x = map(int, input().split())\nnums = list(map(int, input().split()))\nans = -1\nfor i, v in enumerate(nums):\n    if v == x:\n        ans = i\n        break\nprint(ans)\n',
  JS_IN + "const [n, x] = lines[0].trim().split(/\\s+/).map(Number);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nlet ans = -1;\nfor (let i = 0; i < n; i++) {\n  if (nums[i] === x) { ans = i; break; }\n}\nconsole.log(ans);\n",
  'long long n, x;\ncin >> n >> x;\nlong long ans = -1;\nfor (long long i = 0; i < n; i++) {\n    long long v;\n    cin >> v;\n    if (ans == -1 && v == x) ans = i;\n}\ncout << ans << endl;',
  explain='7 first appears at 0-based index 1.',
  starters_override=override_n_target_list('x', 'nums')),

P('binary-search', 'Binary Search', 'i01-searching', 52, 30, ['arrays', 'searching', 'binary-search'],
  'Given an array of `n` **strictly increasing** integers and a target value `x`, use binary search to return the 0-based index of `x`. If `x` is not present, print `-1`.',
  'Line 1: two integers `n` and `x`.\nLine 2: `n` strictly increasing integers.',
  'One integer: the 0-based index of `x`, or `-1`.',
  '1 <= n <= 10^4\n-10^9 <= nums[i], x <= 10^9',
  [],
  [
      '6 14\n-5 0 3 9 14 27',
      '5 6\n1 3 5 7 9',
      '1 5\n5',
      '1 4\n5',
      '5 -10\n-10 -4 0 2 8',
      _fmt_n_target(_large_sorted_distinct, _large_sorted_distinct[len(_large_sorted_distinct) // 3]),
  ],
  'n, x = map(int, input().split())\nnums = list(map(int, input().split()))\nlo, hi = 0, n - 1\nans = -1\nwhile lo <= hi:\n    mid = (lo + hi) // 2\n    if nums[mid] == x:\n        ans = mid\n        break\n    if nums[mid] < x:\n        lo = mid + 1\n    else:\n        hi = mid - 1\nprint(ans)\n',
  JS_IN + "const [n, x] = lines[0].trim().split(/\\s+/).map(Number);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nlet lo = 0, hi = n - 1, ans = -1;\nwhile (lo <= hi) {\n  const mid = (lo + hi) >> 1;\n  if (nums[mid] === x) { ans = mid; break; }\n  if (nums[mid] < x) lo = mid + 1;\n  else hi = mid - 1;\n}\nconsole.log(ans);\n",
  'long long n, x;\ncin >> n >> x;\nvector<long long> nums(n);\nfor (long long i = 0; i < n; i++) cin >> nums[i];\nlong long lo = 0, hi = n - 1, ans = -1;\nwhile (lo <= hi) {\n    long long mid = lo + (hi - lo) / 2;\n    if (nums[mid] == x) { ans = mid; break; }\n    if (nums[mid] < x) lo = mid + 1;\n    else hi = mid - 1;\n}\ncout << ans << endl;',
  explain='14 is at index 4 in [-5, 0, 3, 9, 14, 27].',
  starters_override=override_n_target_list('x', 'nums')),

P('count-occurrences', 'Count Occurrences', 'i01-searching', 53, 30, ['arrays', 'searching'],
  'Given `n` integers and a target integer `x`, count how many times `x` occurs in the array.',
  'Line 1: two integers `n` and `x`.\nLine 2: `n` space-separated integers.',
  'One integer: the frequency of `x` in the array.',
  '1 <= n <= 10^4\n-10^9 <= nums[i], x <= 10^9',
  [],
  [
      '6 4\n4 1 4 9 4 -2',
      '5 7\n1 2 3 4 5',
      '1 -8\n-8',
      '5 0\n0 0 0 0 0',
      '4 -1\n-1 -2 -1 3',
      _fmt_n_target(_large_sorted_dups, _large_sorted_dups[2000]),
  ],
  'n, x = map(int, input().split())\nnums = list(map(int, input().split()))\nprint(sum(1 for v in nums if v == x))\n',
  JS_IN + "const [n, x] = lines[0].trim().split(/\\s+/).map(Number);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nlet c = 0;\nfor (let i = 0; i < n; i++) if (nums[i] === x) c++;\nconsole.log(c);\n",
  'long long n, x;\ncin >> n >> x;\nlong long c = 0;\nfor (long long i = 0; i < n; i++) {\n    long long v;\n    cin >> v;\n    if (v == x) c++;\n}\ncout << c << endl;',
  explain='4 appears three times (at indices 0, 2, and 4).',
  starters_override=override_n_target_list('x', 'nums')),

P('smallest-and-largest', 'Smallest and Largest', 'i01-searching', 54, 30, ['arrays', 'searching'],
  'Given `n` integers, find both the minimum and maximum values in a single scan and print them separated by a space.',
  'Line 1: integer `n`.\nLine 2: `n` space-separated integers.',
  'One line with two integers: `<minimum> <maximum>`.',
  '1 <= n <= 10^4\n-10^9 <= nums[i] <= 10^9',
  [('intlist', ['n', 'nums'])],
  [
      '5\n8 -3 12 0 4',
      '1\n99',
      '4\n-5 -5 -5 -5',
      '3\n-100 -2 -50',
      '6\n7 7 1 9 1 9',
      _fmt_arr(_large_sort),
  ],
  'n = int(input())\nnums = list(map(int, input().split()))\nprint(min(nums), max(nums))\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nlet lo = nums[0], hi = nums[0];\nfor (let i = 1; i < n; i++) {\n  if (nums[i] < lo) lo = nums[i];\n  if (nums[i] > hi) hi = nums[i];\n}\nconsole.log(lo + ' ' + hi);\n",
  'long long n;\ncin >> n;\nlong long v;\ncin >> v;\nlong long lo = v, hi = v;\nfor (long long i = 1; i < n; i++) {\n    cin >> v;\n    if (v < lo) lo = v;\n    if (v > hi) hi = v;\n}\ncout << lo << " " << hi << endl;',
  explain='The minimum is -3 and the maximum is 12.'),

P('remove-duplicates-sorted', 'Remove Duplicates from Sorted Array', 'i01-searching', 55, 30, ['arrays', 'searching'],
  'Given a sorted (non-decreasing) array of `n` integers, remove duplicate values while preserving ascending order.\n\nPrint the number of unique values `k` on the first line, and the `k` unique integers separated by spaces on the second line.',
  'Line 1: integer `n`.\nLine 2: `n` non-decreasing integers.',
  'Line 1: integer `k`.\nLine 2: `k` space-separated unique integers.',
  '1 <= n <= 10^4\n-10^9 <= nums[i] <= 10^9',
  [('intlist', ['n', 'nums'])],
  [
      '7\n1 1 2 3 3 3 5',
      '4\n-2 -2 -2 -2',
      '1\n0',
      '5\n-10 -3 0 4 9',
      '6\n-5 -5 0 0 8 8',
      _fmt_arr(_large_sorted_dups),
  ],
  'n = int(input())\nnums = list(map(int, input().split()))\nuniques = []\nfor v in nums:\n    if not uniques or uniques[-1] != v:\n        uniques.append(v)\nprint(len(uniques))\nprint(*uniques)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nconst uniq = [];\nfor (let i = 0; i < n; i++) {\n  if (uniq.length === 0 || uniq[uniq.length - 1] !== nums[i]) uniq.push(nums[i]);\n}\nconsole.log(uniq.length);\nconsole.log(uniq.join(' '));\n",
  'long long n;\ncin >> n;\nvector<long long> uniq;\nfor (long long i = 0; i < n; i++) {\n    long long v;\n    cin >> v;\n    if (uniq.empty() || uniq.back() != v) uniq.push_back(v);\n}\ncout << uniq.size() << endl;\nfor (size_t i = 0; i < uniq.size(); i++) {\n    if (i > 0) cout << " ";\n    cout << uniq[i];\n}\ncout << endl;',
  explain='Keeping only the first copy of each value gives 4 unique integers: 1 2 3 5.'),

# ---------------------------------------------------------------- I2: sorting (35 XP)
P('sort-the-numbers', 'Sort the Numbers', 'i02-sorting', 56, 35, ['sorting', 'arrays'],
  'Read `n` integers and print them sorted in ascending (non-decreasing) order on one line, separated by spaces.',
  'Line 1: integer `n`.\nLine 2: `n` space-separated integers.',
  'One line containing the `n` sorted integers separated by spaces.',
  '1 <= n <= 10^4\n-10^9 <= nums[i] <= 10^9',
  [('intlist', ['n', 'nums'])],
  [
      '5\n4 -1 9 0 4',
      '1\n7',
      '4\n4 3 2 1',
      '5\n-10 -20 0 -5 -10',
      '3\n1 2 3',
      _fmt_arr(_large_sort),
  ],
  'n = int(input())\nnums = list(map(int, input().split()))\nnums.sort()\nprint(*nums)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst nums = lines[1].trim().split(/\\s+/).map(Number).slice(0, n);\nnums.sort(function(a, b) { return a - b; });\nconsole.log(nums.join(' '));\n",
  'long long n;\ncin >> n;\nvector<long long> nums(n);\nfor (long long i = 0; i < n; i++) cin >> nums[i];\nsort(nums.begin(), nums.end());\nfor (long long i = 0; i < n; i++) {\n    if (i > 0) cout << " ";\n    cout << nums[i];\n}\ncout << endl;',
  explain='Sorting [4, -1, 9, 0, 4] in ascending order produces -1 0 4 4 9.'),

P('bubble-sort-swaps', 'Bubble Sort Swaps', 'i02-sorting', 57, 35, ['sorting', 'arrays'],
  'Standard Bubble Sort repeatedly scans from left to right and swaps adjacent pairs whenever `a[j] > a[j + 1]`, stopping early if a pass performs zero swaps.\n\nGiven an array of `n` integers, compute the **total number of swaps** made until the array is sorted.',
  'Line 1: integer `n`.\nLine 2: `n` space-separated integers.',
  'One integer: the total number of adjacent swaps performed.',
  '1 <= n <= 1000\n-10^6 <= a[i] <= 10^6',
  [('intlist', ['n', 'a'])],
  [
      '4\n4 3 1 2',
      '5\n1 2 3 4 5',
      '1\n10',
      '5\n5 4 3 2 1',
      '5\n2 -1 2 -1 0',
      _fmt_arr(_large_bubble),
  ],
  'n = int(input())\na = list(map(int, input().split()))\nswaps = 0\nfor i in range(n):\n    changed = False\n    for j in range(0, n - 1 - i):\n        if a[j] > a[j + 1]:\n            a[j], a[j + 1] = a[j + 1], a[j]\n            swaps += 1\n            changed = True\n    if not changed:\n        break\nprint(swaps)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst a = lines[1].trim().split(/\\s+/).map(Number);\nlet swaps = 0;\nfor (let i = 0; i < n; i++) {\n  let changed = false;\n  for (let j = 0; j < n - 1 - i; j++) {\n    if (a[j] > a[j + 1]) {\n      const t = a[j]; a[j] = a[j + 1]; a[j + 1] = t;\n      swaps++;\n      changed = true;\n    }\n  }\n  if (!changed) break;\n}\nconsole.log(swaps);\n",
  'long long n;\ncin >> n;\nvector<long long> a(n);\nfor (long long i = 0; i < n; i++) cin >> a[i];\nlong long swaps = 0;\nfor (long long i = 0; i < n; i++) {\n    bool changed = false;\n    for (long long j = 0; j < n - 1 - i; j++) {\n        if (a[j] > a[j + 1]) {\n            swap(a[j], a[j + 1]);\n            swaps++;\n            changed = true;\n        }\n    }\n    if (!changed) break;\n}\ncout << swaps << endl;',
  explain='[4,3,1,2] -> 5 swaps: (4,3), (4,1), (4,2), (3,1), (3,2).'),

P('merge-two-sorted-arrays', 'Merge Two Sorted Arrays', 'i02-sorting', 58, 35, ['sorting', 'two-pointers'],
  'Given two sorted (non-decreasing) arrays `a` of length `n` and `b` of length `m`, merge them in linear time into a single sorted array of length `n + m`.',
  'Line 1: integer `n`.\nLine 2: `n` sorted integers for `a`.\nLine 3: integer `m`.\nLine 4: `m` sorted integers for `b`.',
  'One line containing the `n + m` merged integers in non-decreasing order.',
  '1 <= n, m <= 5000\n-10^9 <= a[i], b[j] <= 10^9',
  [('intlist', ['n', 'a']), ('intlist', ['m', 'b'])],
  [
      '3\n1 4 7\n4\n2 3 4 9',
      '2\n-5 0\n2\n-10 5',
      '1\n1\n1\n1',
      '3\n10 20 30\n2\n1 2',
      '4\n-8 -3 0 6\n3\n-3 2 10',
      _fmt_arr(_large_merge_a) + '\n' + _fmt_arr(_large_merge_b),
  ],
  'n = int(input())\na = list(map(int, input().split()))\nm = int(input())\nb = list(map(int, input().split()))\ni = j = 0\nmerged = []\nwhile i < n and j < m:\n    if a[i] <= b[j]:\n        merged.append(a[i])\n        i += 1\n    else:\n        merged.append(b[j])\n        j += 1\nmerged.extend(a[i:])\nmerged.extend(b[j:])\nprint(*merged)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst a = lines[1].trim().split(/\\s+/).map(Number);\nconst m = parseInt(lines[2], 10);\nconst b = lines[3].trim().split(/\\s+/).map(Number);\nlet i = 0, j = 0;\nconst out = [];\nwhile (i < n && j < m) {\n  if (a[i] <= b[j]) out.push(a[i++]);\n  else out.push(b[j++]);\n}\nwhile (i < n) out.push(a[i++]);\nwhile (j < m) out.push(b[j++]);\nconsole.log(out.join(' '));\n",
  'long long n, m;\ncin >> n;\nvector<long long> a(n);\nfor (long long i = 0; i < n; i++) cin >> a[i];\ncin >> m;\nvector<long long> b(m);\nfor (long long i = 0; i < m; i++) cin >> b[i];\nvector<long long> out;\nout.reserve(n + m);\nlong long i = 0, j = 0;\nwhile (i < n && j < m) {\n    if (a[i] <= b[j]) out.push_back(a[i++]);\n    else out.push_back(b[j++]);\n}\nwhile (i < n) out.push_back(a[i++]);\nwhile (j < m) out.push_back(b[j++]);\nfor (size_t k = 0; k < out.size(); k++) {\n    if (k > 0) cout << " ";\n    cout << out[k];\n}\ncout << endl;',
  explain='Interleaving [1, 4, 7] and [2, 3, 4, 9] keeps elements sorted: 1 2 3 4 4 7 9.'),

P('median-of-an-array', 'Median of an Array', 'i02-sorting', 59, 35, ['sorting', 'math'],
  'Given an unsorted list of `n` integers, compute its **median** formatted to **exactly 1 decimal place**.\n\nIf `n` is odd, the median is the middle sorted value; if `n` is even, it is the average of the two middle sorted values.',
  'Line 1: integer `n`.\nLine 2: `n` space-separated integers.',
  'The median formatted with exactly 1 decimal place (e.g. `4.0` or `3.5`).',
  '1 <= n <= 10^4\n-10^6 <= nums[i] <= 10^6',
  [('intlist', ['n', 'nums'])],
  [
      '5\n7 1 9 3 5',
      '4\n2 4 3 10',
      '1\n-8',
      '2\n-3 2',
      '4\n-5 5 1 -1',
      _fmt_arr(_large_sort),
  ],
  'n = int(input())\nnums = sorted(map(int, input().split()))\nif n % 2 == 1:\n    med = float(nums[n // 2])\nelse:\n    med = (nums[n // 2 - 1] + nums[n // 2]) / 2.0\nif med == 0:\n    med = 0.0\nprint(f"{med:.1f}")\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst nums = lines[1].trim().split(/\\s+/).map(Number).slice(0, n);\nnums.sort(function(a, b) { return a - b; });\nlet med = n % 2 === 1 ? nums[(n - 1) / 2] : (nums[n / 2 - 1] + nums[n / 2]) / 2;\nif (med === 0) med = 0;\nconsole.log(med.toFixed(1));\n",
  'long long n;\ncin >> n;\nvector<long long> nums(n);\nfor (long long i = 0; i < n; i++) cin >> nums[i];\nsort(nums.begin(), nums.end());\ndouble med = (n % 2 == 1) ? (double)nums[n / 2] : (nums[n / 2 - 1] + nums[n / 2]) / 2.0;\nif (med == 0.0) med = 0.0;\ncout << fixed << setprecision(1) << med << endl;',
  explain='Sorted [1, 3, 5, 7, 9] has middle element 5 -> 5.0.'),

P('kth-smallest-element', 'K-th Smallest Element', 'i02-sorting', 60, 35, ['sorting', 'arrays'],
  'Given `n` integers (possibly with duplicates) and an integer `k` (`1 <= k <= n`), find the `k`-th smallest value in sorted ascending order (1-based).',
  'Line 1: two integers `n` and `k`.\nLine 2: `n` space-separated integers.',
  'One integer: the `k`-th smallest element.',
  '1 <= k <= n <= 10^4\n-10^9 <= nums[i] <= 10^9',
  [],
  [
      '6 3\n7 10 4 3 20 15',
      '5 4\n2 2 5 5 1',
      '1 1\n-9',
      '4 1\n9 -2 4 -10',
      '4 4\n9 -2 4 -10',
      _fmt_n_target(_large_sort, 2345),
  ],
  'n, k = map(int, input().split())\nnums = sorted(map(int, input().split()))\nprint(nums[k - 1])\n',
  JS_IN + "const [n, k] = lines[0].trim().split(/\\s+/).map(Number);\nconst nums = lines[1].trim().split(/\\s+/).map(Number).slice(0, n);\nnums.sort(function(a, b) { return a - b; });\nconsole.log(nums[k - 1]);\n",
  'long long n, k;\ncin >> n >> k;\nvector<long long> nums(n);\nfor (long long i = 0; i < n; i++) cin >> nums[i];\nsort(nums.begin(), nums.end());\ncout << nums[k - 1] << endl;',
  explain='Sorted array is [3, 4, 7, 10, 15, 20]; the 3rd element is 7.',
  starters_override=override_n_target_list('k', 'nums')),

# ---------------------------------------------------------------- I3: strings (35 XP)
P('valid-anagram', 'Valid Anagram', 'i03-strings', 61, 35, ['strings', 'hashing', 'sorting'],
  'Two lowercase words are anagrams if one can be rearranged using the exact same letters with the exact same frequencies to form the other.\n\nRead two words `s` and `t` and print `Yes` if they are anagrams, otherwise `No`.',
  'Line 1: word `s`.\nLine 2: word `t`.',
  'Print `Yes` or `No`.',
  '1 <= len(s), len(t) <= 10^4\nLowercase English letters a-z only',
  [('line', 's'), ('line', 't')],
  [
      'listen\nsilent',
      'rat\ncar',
      'a\na',
      'aabb\nabbb',
      'abc\nabcd',
      _large_s_chars + '\n' + _large_s_chars[::-1],
  ],
  's = input().strip()\nt = input().strip()\nprint("Yes" if len(s) == len(t) and sorted(s) == sorted(t) else "No")\n',
  JS_IN + "const s = lines[0].trim();\nconst t = lines[1].trim();\nif (s.length !== t.length) {\n  console.log('No');\n} else {\n  const a = s.split('').sort().join('');\n  const b = t.split('').sort().join('');\n  console.log(a === b ? 'Yes' : 'No');\n}\n",
  'string s, t;\ncin >> s >> t;\nsort(s.begin(), s.end());\nsort(t.begin(), t.end());\ncout << (s == t ? "Yes" : "No") << endl;',
  explain='"listen" and "silent" contain the exact same letters.'),

P('longest-word-sentence', 'Longest Word in a Sentence', 'i03-strings', 62, 35, ['strings'],
  'Read a sentence of space-separated words and print the **longest word**. If multiple words share the maximum length, print the **first** one that appears.',
  'One line containing one or more space-separated words.',
  'One line: the longest word (earliest on tie).',
  '1 <= total length <= 50,000',
  [('words', 'words')],
  [
      'practice makes algorithms intuitive',
      'red blue green yellow',
      'hello',
      'cat dog fox',
      'a bb ccc dd eee f',
      _large_words,
  ],
  'words = input().split()\nbest = words[0]\nfor w in words[1:]:\n    if len(w) > len(best):\n        best = w\nprint(best)\n',
  JS_IN + "const words = lines[0].trim().split(/\\s+/).filter(Boolean);\nlet best = words[0];\nfor (let i = 1; i < words.length; i++) {\n  if (words[i].length > best.length) best = words[i];\n}\nconsole.log(best);\n",
  'string line;\ngetline(cin >> ws, line);\nistringstream iss(line);\nstring w, best;\nwhile (iss >> w) {\n    if (w.size() > best.size()) best = w;\n}\ncout << best << endl;',
  explain='"algorithms" has 10 characters, which is longer than any other word.'),

P('caesar-cipher', 'Caesar Cipher', 'i03-strings', 63, 35, ['strings'],
  'Encrypt a line of text using a Caesar shift of `k` positions: every English letter shifts forward by `k` places in the alphabet (wrapping from `z` back to `a`, preserving uppercase/lowercase), while spaces, digits, and punctuation stay unchanged.',
  'Line 1: integer `k`.\nLine 2: line of text `s`.',
  'One line: the shifted text.',
  '0 <= k <= 10^9\n1 <= len(s) <= 10^4',
  [('int', 'k'), ('line', 's')],
  [
      '3\nHello, World!',
      '26\nKeep Same 123',
      '1\nzZ aA!',
      '0\nNo Change',
      '1000000000\nSkillForge-150',
      '13\n' + _large_s_chars,
  ],
  'k = int(input()) % 26\ns = input()\nout = []\nfor ch in s:\n    if "a" <= ch <= "z":\n        out.append(chr((ord(ch) - 97 + k) % 26 + 97))\n    elif "A" <= ch <= "Z":\n        out.append(chr((ord(ch) - 65 + k) % 26 + 65))\n    else:\n        out.append(ch)\nprint("".join(out))\n',
  JS_IN + "const k = parseInt(lines[0], 10) % 26;\nconst s = lines[1].replace(/\\r$/, '');\nlet out = '';\nfor (let i = 0; i < s.length; i++) {\n  const code = s.charCodeAt(i);\n  if (code >= 97 && code <= 122) out += String.fromCharCode(((code - 97 + k) % 26) + 97);\n  else if (code >= 65 && code <= 90) out += String.fromCharCode(((code - 65 + k) % 26) + 65);\n  else out += s[i];\n}\nconsole.log(out);\n",
  'long long k;\ncin >> k;\nk %= 26;\nstring s;\ngetline(cin >> ws, s);\nfor (char& ch : s) {\n    if (ch >= \'a\' && ch <= \'z\') ch = char(\'a\' + (ch - \'a\' + k) % 26);\n    else if (ch >= \'A\' && ch <= \'Z\') ch = char(\'A\' + (ch - \'A\' + k) % 26);\n}\ncout << s << endl;',
  explain='Shifting by 3 turns H->K, e->h, l->o, leaving comma and space intact.'),

P('run-length-encoding', 'Run-Length Encoding', 'i03-strings', 64, 35, ['strings'],
  'Compress a word by replacing every maximal consecutive run of the same character `c` of length `count` with `c` followed immediately by `count` (for example, `aaabbc` becomes `a3b2c1`).',
  'One line containing a word `s` (letters only, no spaces).',
  'One line: the run-length encoded string.',
  '1 <= len(s) <= 10^4',
  [('line', 's')],
  [
      'aaabbc',
      'abcd',
      'X',
      'zzzzzz',
      'aabbbbaaa',
      _large_s_chars,
  ],
  's = input().strip()\nout = []\ni = 0\nn = len(s)\nwhile i < n:\n    j = i\n    while j < n and s[j] == s[i]:\n        j += 1\n    out.append(s[i] + str(j - i))\n    i = j\nprint("".join(out))\n',
  JS_IN + "const s = lines[0].trim();\nlet out = '';\nfor (let i = 0; i < s.length; ) {\n  let j = i;\n  while (j < s.length && s[j] === s[i]) j++;\n  out += s[i] + String(j - i);\n  i = j;\n}\nconsole.log(out);\n",
  'string s;\ncin >> s;\nstring out;\nsize_t i = 0;\nwhile (i < s.size()) {\n    size_t j = i;\n    while (j < s.size() && s[j] == s[i]) j++;\n    out.push_back(s[i]);\n    out += to_string(j - i);\n    i = j;\n}\ncout << out << endl;',
  explain='Three a\'s, two b\'s, and one c encode as a3b2c1.'),

P('longest-common-prefix', 'Longest Common Prefix', 'i03-strings', 65, 35, ['strings'],
  'Given `n` words, find the longest prefix string shared by **every** word. If the words do not share any common prefix, print `-1`.',
  'Line 1: integer `n`.\nNext `n` lines: one word per line.',
  'The longest common prefix string, or `-1` if it is empty.',
  '1 <= n <= 1000\n1 <= word length <= 1000',
  [('words', ['n', 'words'])],
  [
      '3\nflower\nflow\nflight',
      '3\ndog\nracecar\ncar',
      '1\nsolo',
      '4\nabc\nabc\nabc\nabc',
      '3\na\nab\nabc',
      '500\n' + '\n'.join(['prefix_' + str(i) for i in range(500)]),
  ],
  'n = int(input())\nwords = [input().strip() for _ in range(n)]\npref = words[0]\nfor w in words[1:]:\n    while not w.startswith(pref):\n        pref = pref[:-1]\n        if not pref:\n            break\nprint(pref if pref else -1)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst words = lines.slice(1, 1 + n).map(function(l) { return l.trim(); });\nlet pref = words[0];\nfor (let i = 1; i < n; i++) {\n  while (pref.length > 0 && words[i].indexOf(pref) !== 0) {\n    pref = pref.slice(0, -1);\n  }\n}\nconsole.log(pref.length > 0 ? pref : -1);\n",
  'long long n;\ncin >> n;\nvector<string> words(n);\nfor (long long i = 0; i < n; i++) cin >> words[i];\nstring pref = words[0];\nfor (long long i = 1; i < n; i++) {\n    while (!pref.empty() && words[i].compare(0, pref.size(), pref) != 0) {\n        pref.pop_back();\n    }\n}\ncout << (pref.empty() ? "-1" : pref) << endl;',
  explain='All three words begin with "fl".'),

# ---------------------------------------------------------------- I4: hashing (40 XP)
P('pair-with-given-sum', 'Pair With Given Sum', 'i04-hashing', 66, 40, ['hashing', 'arrays'],
  'Given an unsorted array of `n` integers and a `target` sum, determine whether there exist **two distinct indices** `i != j` such that `nums[i] + nums[j] == target`.\n\nPrint `Yes` if such a pair exists, otherwise `No`.',
  'Line 1: two integers `n` and `target`.\nLine 2: `n` space-separated integers.',
  'Print `Yes` or `No`.',
  '1 <= n <= 10^4\n-10^9 <= nums[i], target <= 10^9',
  [],
  [
      '5 9\n2 11 7 15 -4',
      '4 8\n4 1 2 3',
      '5 8\n4 1 2 4 3',
      '1 10\n10',
      '4 -5\n-2 7 -3 1',
      _fmt_n_target(_large_sort, _large_sort[100] + _large_sort[3500]),
  ],
  'n, target = map(int, input().split())\nnums = list(map(int, input().split()))\nseen = set()\nfound = False\nfor x in nums:\n    if (target - x) in seen:\n        found = True\n        break\n    seen.add(x)\nprint("Yes" if found else "No")\n',
  JS_IN + "const [n, target] = lines[0].trim().split(/\\s+/).map(Number);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nconst seen = new Set();\nlet found = false;\nfor (let i = 0; i < n; i++) {\n  if (seen.has(target - nums[i])) { found = true; break; }\n  seen.add(nums[i]);\n}\nconsole.log(found ? 'Yes' : 'No');\n",
  'long long n, target;\ncin >> n >> target;\nunordered_set<long long> seen;\nbool found = false;\nfor (long long i = 0; i < n; i++) {\n    long long x;\n    cin >> x;\n    if (!found && seen.count(target - x)) found = true;\n    seen.insert(x);\n}\ncout << (found ? "Yes" : "No") << endl;',
  explain='2 + 7 = 9 using two distinct positions.',
  starters_override=override_n_target_list('target', 'nums')),

P('first-non-repeating-char', 'First Non-Repeating Character', 'i04-hashing', 67, 40, ['hashing', 'strings'],
  'Read a word `s` and print the **first character** (from left to right) that occurs **exactly once** in `s`. If every character repeats, print `-1`.',
  'One line containing a word `s` (no spaces).',
  'One character, or `-1` if none exists.',
  '1 <= len(s) <= 10^4',
  [('line', 's')],
  [
      'swiss',
      'aabbcc',
      'z',
      'abacabadabacaba',
      'leetcode_style',
      _large_s_chars + 'z',
  ],
  's = input().strip()\nfreq = {}\nfor ch in s:\n    freq[ch] = freq.get(ch, 0) + 1\nans = "-1"\nfor ch in s:\n    if freq[ch] == 1:\n        ans = ch\n        break\nprint(ans)\n',
  JS_IN + "const s = lines[0].trim();\nconst freq = Object.create(null);\nfor (let i = 0; i < s.length; i++) freq[s[i]] = (freq[s[i]] || 0) + 1;\nlet ans = '-1';\nfor (let i = 0; i < s.length; i++) {\n  if (freq[s[i]] === 1) { ans = s[i]; break; }\n}\nconsole.log(ans);\n",
  'string s;\ncin >> s;\nunordered_map<char, int> freq;\nfor (char ch : s) freq[ch]++;\nstring ans = "-1";\nfor (char ch : s) {\n    if (freq[ch] == 1) { ans = string(1, ch); break; }\n}\ncout << ans << endl;',
  explain='In "swiss", "s" appears 3 times and "i" appears once, but "w" comes first.'),

P('most-frequent-element', 'Most Frequent Element', 'i04-hashing', 68, 40, ['hashing', 'arrays'],
  'Given `n` integers, find the integer that appears most often. If two or more values tie for the highest frequency, print the **smallest** one.',
  'Line 1: integer `n`.\nLine 2: `n` space-separated integers.',
  'One integer: the mode (smallest value on a tie).',
  '1 <= n <= 10^4\n-10^9 <= nums[i] <= 10^9',
  [('intlist', ['n', 'nums'])],
  [
      '7\n3 1 4 1 5 9 3',
      '5\n-2 -2 5 5 1',
      '1\n100',
      '4\n9 9 9 9',
      '6\n10 -1 10 -1 0 0',
      _fmt_arr(_large_sorted_dups),
  ],
  'n = int(input())\nnums = list(map(int, input().split()))\nfreq = {}\nfor x in nums:\n    freq[x] = freq.get(x, 0) + 1\nbest_val = None\nbest_cnt = -1\nfor val, cnt in freq.items():\n    if cnt > best_cnt or (cnt == best_cnt and val < best_val):\n        best_cnt = cnt\n        best_val = val\nprint(best_val)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nconst freq = new Map();\nfor (let i = 0; i < n; i++) freq.set(nums[i], (freq.get(nums[i]) || 0) + 1);\nlet bestVal = nums[0], bestCnt = -1;\nfreq.forEach(function(cnt, val) {\n  if (cnt > bestCnt || (cnt === bestCnt && val < bestVal)) {\n    bestCnt = cnt; bestVal = val;\n  }\n});\nconsole.log(bestVal);\n",
  'long long n;\ncin >> n;\nunordered_map<long long, long long> freq;\nfor (long long i = 0; i < n; i++) {\n    long long x;\n    cin >> x;\n    freq[x]++;\n}\nlong long bestVal = 0, bestCnt = -1;\nfor (const auto& kv : freq) {\n    if (kv.second > bestCnt || (kv.second == bestCnt && kv.first < bestVal)) {\n        bestCnt = kv.second;\n        bestVal = kv.first;\n    }\n}\ncout << bestVal << endl;',
  explain='Both 1 and 3 appear twice; choosing the smaller value gives 1.'),

P('count-distinct-elements', 'Count Distinct Elements', 'i04-hashing', 69, 40, ['hashing', 'arrays'],
  'Given `n` integers, count how many **distinct** values appear in the array.',
  'Line 1: integer `n`.\nLine 2: `n` space-separated integers.',
  'One integer: the number of unique values.',
  '1 <= n <= 10^4\n-10^9 <= nums[i] <= 10^9',
  [('intlist', ['n', 'nums'])],
  [
      '6\n4 2 4 9 -1 2',
      '5\n7 7 7 7 7',
      '1\n0',
      '4\n-5 5 -5 5',
      '5\n1 2 3 4 5',
      _fmt_arr(_large_sorted_dups),
  ],
  'n = int(input())\nnums = list(map(int, input().split()))\nprint(len(set(nums)))\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst nums = lines[1].trim().split(/\\s+/).map(Number).slice(0, n);\nconsole.log(new Set(nums).size);\n",
  'long long n;\ncin >> n;\nunordered_set<long long> s;\nfor (long long i = 0; i < n; i++) {\n    long long x;\n    cin >> x;\n    s.insert(x);\n}\ncout << s.size() << endl;',
  explain='The unique values are -1, 2, 4, and 9 -> 4 distinct elements.'),

P('isomorphic-strings', 'Isomorphic Strings', 'i04-hashing', 70, 40, ['hashing', 'strings'],
  'Two words `s` and `t` are **isomorphic** if they have the same length and every character in `s` can be replaced consistently with a unique character in `t` (no two different characters in `s` map to the same character in `t`, and a character in `s` always maps to the same character in `t`).\n\nPrint `Yes` or `No`.',
  'Line 1: word `s`.\nLine 2: word `t`.',
  'Print `Yes` or `No`.',
  '1 <= len(s), len(t) <= 10^4',
  [('line', 's'), ('line', 't')],
  [
      'paper\ntitle',
      'foo\nbar',
      'ab\naa',
      'a\nz',
      'abc\nab',
      _large_s_chars + '\n' + _large_s_chars.translate(str.maketrans('abcdef', 'uvwxyz')),
  ],
  's = input().strip()\nt = input().strip()\nif len(s) != len(t):\n    print("No")\nelse:\n    s2t, t2s = {}, {}\n    ok = True\n    for cs, ct in zip(s, t):\n        if cs in s2t and s2t[cs] != ct:\n            ok = False\n            break\n        if ct in t2s and t2s[ct] != cs:\n            ok = False\n            break\n        s2t[cs] = ct\n        t2s[ct] = cs\n    print("Yes" if ok else "No")\n',
  JS_IN + "const s = lines[0].trim();\nconst t = lines[1].trim();\nif (s.length !== t.length) {\n  console.log('No');\n} else {\n  const s2t = Object.create(null), t2s = Object.create(null);\n  let ok = true;\n  for (let i = 0; i < s.length; i++) {\n    const cs = s[i], ct = t[i];\n    if ((s2t[cs] !== undefined && s2t[cs] !== ct) || (t2s[ct] !== undefined && t2s[ct] !== cs)) {\n      ok = false; break;\n    }\n    s2t[cs] = ct; t2s[ct] = cs;\n  }\n  console.log(ok ? 'Yes' : 'No');\n}\n",
  'string s, t;\ncin >> s >> t;\nif (s.size() != t.size()) {\n    cout << "No" << endl;\n} else {\n    unordered_map<char, char> s2t, t2s;\n    bool ok = true;\n    for (size_t i = 0; i < s.size(); i++) {\n        char cs = s[i], ct = t[i];\n        if ((s2t.count(cs) && s2t[cs] != ct) || (t2s.count(ct) && t2s[ct] != cs)) {\n            ok = false;\n            break;\n        }\n        s2t[cs] = ct;\n        t2s[ct] = cs;\n    }\n    cout << (ok ? "Yes" : "No") << endl;\n}',
  explain='p->t, a->i, e->l, r->e is a valid one-to-one mapping between "paper" and "title".'),

# ---------------------------------------------------------------- I5: two-pointers-windows (45 XP)
P('two-sum-sorted-array', 'Two Sum on a Sorted Array', 'i05-two-pointers-windows', 71, 45, ['two-pointers', 'arrays'],
  'Given an array of `n` integers sorted in **non-decreasing** order and a `target` sum, find two **1-based** indices `i < j` such that `nums[i - 1] + nums[j - 1] == target`.\n\nIf multiple pairs qualify, print the pair with the **smallest `i`** (and if tied on `i`, the **smallest `j`**). If no valid pair exists, print `-1`.',
  'Line 1: two integers `n` and `target`.\nLine 2: `n` sorted integers.',
  'Either `i j` (1-based indices) or `-1`.',
  '1 <= n <= 10^4\n-10^9 <= nums[i], target <= 10^9',
  [],
  [
      '4 9\n2 7 11 15',
      '4 10\n1 2 3 4',
      '5 8\n1 4 4 4 9',
      '2 -1\n-3 2',
      '1 5\n5',
      _fmt_n_target(_large_sorted_distinct, _large_sorted_distinct[120] + _large_sorted_distinct[-150]),
  ],
  'n, target = map(int, input().split())\nnums = list(map(int, input().split()))\nl, r = 0, n - 1\nans = None\nwhile l < r:\n    s = nums[l] + nums[r]\n    if s == target:\n        while r - 1 > l and nums[r - 1] == nums[r]:\n            r -= 1\n        ans = (l + 1, r + 1)\n        break\n    if s < target:\n        l += 1\n    else:\n        r -= 1\nprint(f"{ans[0]} {ans[1]}" if ans else -1)\n',
  JS_IN + "const [n, target] = lines[0].trim().split(/\\s+/).map(Number);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nlet l = 0, r = n - 1, out = '-1';\nwhile (l < r) {\n  const s = nums[l] + nums[r];\n  if (s === target) {\n    while (r - 1 > l && nums[r - 1] === nums[r]) r--;\n    out = (l + 1) + ' ' + (r + 1);\n    break;\n  }\n  if (s < target) l++;\n  else r--;\n}\nconsole.log(out);\n",
  'long long n, target;\ncin >> n >> target;\nvector<long long> nums(n);\nfor (long long i = 0; i < n; i++) cin >> nums[i];\nlong long l = 0, r = n - 1;\nbool found = false;\nwhile (l < r) {\n    long long s = nums[l] + nums[r];\n    if (s == target) {\n        while (r - 1 > l && nums[r - 1] == nums[r]) r--;\n        cout << (l + 1) << " " << (r + 1) << endl;\n        found = true;\n        break;\n    }\n    if (s < target) l++;\n    else r--;\n}\nif (!found) cout << -1 << endl;',
  explain='nums[0] + nums[1] = 2 + 7 = 9, so 1-based indices are 1 2.',
  starters_override=override_n_target_list('target', 'nums')),

P('max-sum-k-consecutive', 'Maximum Sum of K Consecutive Elements', 'i05-two-pointers-windows', 72, 45, ['sliding-window', 'arrays'],
  'Given `n` integers and a window size `k`, find the maximum possible sum of any `k` consecutive elements using a sliding window.',
  'Line 1: two integers `n` and `k`.\nLine 2: `n` space-separated integers.',
  'One integer: the maximum sum of `k` consecutive elements.',
  '1 <= k <= n <= 10^4\n-10^6 <= nums[i] <= 10^6',
  [],
  [
      '6 3\n2 1 5 1 3 2',
      '4 2\n-8 -3 -5 -10',
      '3 3\n4 -1 6',
      '5 1\n-9 3 0 7 -2',
      '5 2\n5 5 5 5 5',
      _fmt_n_target(_large_sort, 250),
  ],
  'n, k = map(int, input().split())\nnums = list(map(int, input().split()))\ncur = sum(nums[:k])\nbest = cur\nfor i in range(k, n):\n    cur += nums[i] - nums[i - k]\n    if cur > best:\n        best = cur\nprint(best)\n',
  JS_IN + "const [n, k] = lines[0].trim().split(/\\s+/).map(Number);\nconst nums = lines[1].trim().split(/\\s+/).map(Number);\nlet cur = 0;\nfor (let i = 0; i < k; i++) cur += nums[i];\nlet best = cur;\nfor (let i = k; i < n; i++) {\n  cur += nums[i] - nums[i - k];\n  if (cur > best) best = cur;\n}\nconsole.log(best);\n",
  'long long n, k;\ncin >> n >> k;\nvector<long long> nums(n);\nfor (long long i = 0; i < n; i++) cin >> nums[i];\nlong long cur = 0;\nfor (long long i = 0; i < k; i++) cur += nums[i];\nlong long best = cur;\nfor (long long i = k; i < n; i++) {\n    cur += nums[i] - nums[i - k];\n    if (cur > best) best = cur;\n}\ncout << best << endl;',
  explain='The window [5, 1, 3] has sum 9, which is maximum.',
  starters_override=override_n_target_list('k', 'nums')),

P('longest-substring-no-repeats', 'Longest Substring Without Repeats', 'i05-two-pointers-windows', 73, 45, ['sliding-window', 'strings', 'hashing'],
  'Read a word `s` (non-whitespace characters) and find the length of the longest contiguous substring that contains **no repeated characters**.',
  'One line containing `s`.',
  'One integer: the maximum length of a substring with all distinct characters.',
  '1 <= len(s) <= 10^4',
  [('line', 's')],
  [
      'abcabcbb',
      'bbbbb',
      'x',
      'pwwkew',
      'abcdefg',
      _large_s_chars,
  ],
  's = input().strip()\nlast = {}\nleft = 0\nbest = 0\nfor right, ch in enumerate(s):\n    if ch in last and last[ch] >= left:\n        left = last[ch] + 1\n    last[ch] = right\n    if right - left + 1 > best:\n        best = right - left + 1\nprint(best)\n',
  JS_IN + "const s = lines[0].trim();\nconst last = Object.create(null);\nlet left = 0, best = 0;\nfor (let right = 0; right < s.length; right++) {\n  const ch = s[right];\n  if (last[ch] !== undefined && last[ch] >= left) left = last[ch] + 1;\n  last[ch] = right;\n  if (right - left + 1 > best) best = right - left + 1;\n}\nconsole.log(best);\n",
  'string s;\ncin >> s;\nvector<int> last(256, -1);\nint left = 0, best = 0;\nfor (int right = 0; right < (int)s.size(); right++) {\n    unsigned char ch = (unsigned char)s[right];\n    if (last[ch] >= left) left = last[ch] + 1;\n    last[ch] = right;\n    if (right - left + 1 > best) best = right - left + 1;\n}\ncout << best << endl;',
  explain='In "abcabcbb", "abc" has length 3 with all distinct characters.'),

P('container-with-most-water', 'Container With Most Water', 'i05-two-pointers-windows', 74, 45, ['two-pointers', 'arrays', 'greedy'],
  'Given `n` vertical line heights `h[0..n-1]`, choose two lines `i < j` to form a container that holds the maximum amount of water, given by `(j - i) * min(h[i], h[j])`. Print this maximum area.',
  'Line 1: integer `n`.\nLine 2: `n` non-negative integers.',
  'One integer: the maximum container area.',
  '2 <= n <= 10^4\n0 <= h[i] <= 10^6',
  [('intlist', ['n', 'h'])],
  [
      '9\n1 8 6 2 5 4 8 3 7',
      '2\n0 5',
      '2\n4 4',
      '5\n5 5 5 5 5',
      '6\n1 2 3 4 5 6',
      _fmt_arr(_large_heights),
  ],
  'n = int(input())\nh = list(map(int, input().split()))\nl, r = 0, n - 1\nbest = 0\nwhile l < r:\n    area = (r - l) * (h[l] if h[l] < h[r] else h[r])\n    if area > best:\n        best = area\n    if h[l] < h[r]:\n        l += 1\n    else:\n        r -= 1\nprint(best)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst h = lines[1].trim().split(/\\s+/).map(Number);\nlet l = 0, r = n - 1, best = 0;\nwhile (l < r) {\n  const area = (r - l) * (h[l] < h[r] ? h[l] : h[r]);\n  if (area > best) best = area;\n  if (h[l] < h[r]) l++;\n  else r--;\n}\nconsole.log(best);\n",
  'long long n;\ncin >> n;\nvector<long long> h(n);\nfor (long long i = 0; i < n; i++) cin >> h[i];\nlong long l = 0, r = n - 1, best = 0;\nwhile (l < r) {\n    long long area = (r - l) * min(h[l], h[r]);\n    if (area > best) best = area;\n    if (h[l] < h[r]) l++;\n    else r--;\n}\ncout << best << endl;',
  explain='Lines at index 1 (height 8) and index 8 (height 7) hold (8 - 1) * 7 = 49.'),

P('move-zeroes-to-end', 'Move Zeroes to the End', 'i05-two-pointers-windows', 75, 45, ['two-pointers', 'arrays'],
  'Given `n` integers, move all `0` values to the end of the array while preserving the relative order of all non-zero elements. Print the rearranged array.',
  'Line 1: integer `n`.\nLine 2: `n` space-separated integers.',
  'One line containing the `n` rearranged integers separated by spaces.',
  '1 <= n <= 10^4\n-10^9 <= nums[i] <= 10^9',
  [('intlist', ['n', 'nums'])],
  [
      '5\n0 1 0 3 12',
      '4\n0 0 0 0',
      '4\n1 2 3 4',
      '1\n0',
      '6\n-4 0 0 7 -1 0',
      _fmt_arr(_large_zeroes),
  ],
  'n = int(input())\nnums = list(map(int, input().split()))\nw = 0\nfor x in nums:\n    if x != 0:\n        nums[w] = x\n        w += 1\nwhile w < n:\n    nums[w] = 0\n    w += 1\nprint(*nums)\n',
  JS_IN + "const n = parseInt(lines[0], 10);\nconst nums = lines[1].trim().split(/\\s+/).map(Number).slice(0, n);\nlet w = 0;\nfor (let i = 0; i < n; i++) {\n  if (nums[i] !== 0) nums[w++] = nums[i];\n}\nwhile (w < n) nums[w++] = 0;\nconsole.log(nums.join(' '));\n",
  'long long n;\ncin >> n;\nvector<long long> nums(n);\nfor (long long i = 0; i < n; i++) cin >> nums[i];\nlong long w = 0;\nfor (long long i = 0; i < n; i++) {\n    if (nums[i] != 0) nums[w++] = nums[i];\n}\nwhile (w < n) nums[w++] = 0;\nfor (long long i = 0; i < n; i++) {\n    if (i > 0) cout << " ";\n    cout << nums[i];\n}\ncout << endl;',
  explain='Keeping 1, 3, 12 in order and shifting both 0s to the end produces 1 3 12 0 0.'),
]
