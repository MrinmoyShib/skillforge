#!/usr/bin/env python3
"""
Build and verify SkillForge challenges.

For every problem spec it:
  1. checks the Python / JavaScript / C++ reference solutions against every test,
     requiring all three to produce identical output (Python's output becomes the expected output),
  2. checks runtime compatibility (Python 3.8 grammar, Node 12 features, C++17),
  3. generates starter code for the three languages and syntax-checks it,
  4. verifies Python reference speed (<= 1.5s per test) and optional brute timeout (> 10s on large test),
  5. writes data/challenges/<batch>.json in the format the seed command loads.

Usage:
  python tools/problems/build.py tools/problems/specs/batch01.py            # build + verify + write JSON
  python tools/problems/build.py tools/problems/specs/batch01.py --check    # verify only, fail if JSON is out of date (CI)
"""
import ast
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
# Output folder for the generated JSON that the seed command loads (repo-relative).
OUT_DIR = os.path.abspath(os.path.join(HERE, '..', '..', 'backend', 'apps', 'problems', 'data', 'challenges'))
TIMEOUT = 10
MAX_PY_TIME = 1.5


def norm(s):
    lines = [l.rstrip() for l in s.replace('\r', '').split('\n')]
    while lines and lines[-1] == '':
        lines.pop()
    return '\n'.join(lines)


def load_specs(path):
    spec = importlib.util.spec_from_file_location('specs', path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.BATCH, mod.PROBLEMS


# ---------------------------------------------------------------- starters
def _unpack_intlist(names):
    if isinstance(names, (list, tuple)) and len(names) == 2:
        return names[0], names[1]
    if isinstance(names, str):
        return 'n', names
    raise ValueError(f'intlist expects "arr" or ["n", "arr"], got {names!r}')


def _unpack_matrix(names):
    if isinstance(names, (list, tuple)) and len(names) == 3:
        return names[0], names[1], names[2]
    if isinstance(names, str):
        return 'r', 'c', names
    raise ValueError(f'matrix expects "grid" or ["r", "c", "grid"], got {names!r}')


def _unpack_edges(names):
    if isinstance(names, (list, tuple)):
        if len(names) == 4:
            return names[0], names[1], names[2], bool(names[3])
        if len(names) == 3:
            return names[0], names[1], names[2], False
        if len(names) == 2:
            return names[0], names[1], 'edges', False
    if isinstance(names, str):
        return 'n', 'm', names, False
    raise ValueError(f'edges expects "edges" or ["n", "m", "edges"], got {names!r}')


def _unpack_words(names):
    if isinstance(names, (list, tuple)) and len(names) == 2:
        return names[0], names[1]
    if isinstance(names, str):
        return None, names
    raise ValueError(f'words expects "words" or ["n", "words"], got {names!r}')


def starters(p):
    verbose = p['tier'] == 1
    reads = p.get('read', [])
    hint = p.get('hint', '')
    py, js, cp_lines = [], [], []
    extra_cpp_headers = set()

    if hint:
        py.append(f'# {hint}')
        js.append(f'// {hint}')
    if verbose and reads:
        py.append('# Input comes from the keyboard (standard input). print() shows your answer.')
        js.append('// Input comes from standard input. console.log() shows your answer.')
    if reads:
        js += ["const fs = require('fs');", "const lines = fs.readFileSync('/dev/stdin', 'utf8').split('\\n');"]

    has_dynamic_offset = any(
        r[0] in ('matrix', 'edges') or (r[0] == 'words' and isinstance(r[1], (list, tuple)))
        for r in reads[:-1]
    )
    if has_dynamic_offset:
        js.append('let _lineIdx = 0;')

    line_idx = 0
    for r in reads:
        kind, names = r[0], r[1]
        idx_expr = '_lineIdx' if has_dynamic_offset else str(line_idx)

        if kind == 'int':
            py.append(f'{names} = int(input())' + ('  # reads one whole number' if verbose else ''))
            js.append(f'const {names} = parseInt(lines[{idx_expr}], 10);' if has_dynamic_offset else f'const {names} = parseInt(lines[{idx_expr}]);')
            if has_dynamic_offset:
                js.append('_lineIdx += 1;')
            cp_lines.append(f'long long {names};')
            cp_lines.append(f'cin >> {names};')
            line_idx += 1

        elif kind == 'ints':
            py.append(f"{', '.join(names)} = map(int, input().split())")
            js.append(f"const [{', '.join(names)}] = lines[{idx_expr}].split(' ').map(Number);")
            if has_dynamic_offset:
                js.append('_lineIdx += 1;')
            cp_lines.append(f"long long {', '.join(names)};")
            cp_lines.append(f"cin >> {' >> '.join(names)};")
            line_idx += 1

        elif kind == 'line':
            py.append(f'{names} = input()' + ('  # reads one line of text' if verbose else ''))
            js.append(f'const {names} = lines[{idx_expr}];')
            if has_dynamic_offset:
                js.append('_lineIdx += 1;')
            cp_lines.append(f'string {names};')
            cp_lines.append(f'getline(cin >> ws, {names});')
            line_idx += 1

        elif kind == 'intlist':
            count_var, list_var = _unpack_intlist(names)
            extra_cpp_headers.add('#include <vector>')
            py.append(f'{count_var} = int(input())')
            py.append(f'{list_var} = list(map(int, input().split()))')
            if has_dynamic_offset:
                js.append(f'const {count_var} = parseInt(lines[_lineIdx++], 10);')
                js.append(f'const {list_var} = (lines[_lineIdx++] || "").trim().split(/\\s+/).filter(Boolean).map(Number);')
            else:
                js.append(f'const {count_var} = parseInt(lines[{line_idx}], 10);')
                js.append(f'const {list_var} = (lines[{line_idx + 1}] || "").trim().split(/\\s+/).filter(Boolean).map(Number);')
            cp_lines.append(f'long long {count_var};')
            cp_lines.append(f'cin >> {count_var};')
            cp_lines.append(f'vector<long long> {list_var}({count_var});')
            cp_lines.append(f'for (long long i = 0; i < {count_var}; i++) cin >> {list_var}[i];')
            line_idx += 2

        elif kind == 'matrix':
            r_var, c_var, mat_var = _unpack_matrix(names)
            extra_cpp_headers.add('#include <vector>')
            py.append(f'{r_var}, {c_var} = map(int, input().split())')
            py.append(f'{mat_var} = [list(map(int, input().split())) for _ in range({r_var})]')
            if has_dynamic_offset:
                js.append(f'const [{r_var}, {c_var}] = lines[_lineIdx++].trim().split(/\\s+/).map(Number);')
                js.append(f'const {mat_var} = lines.slice(_lineIdx, _lineIdx + {r_var}).map(function(l) {{ return l.trim().split(/\\s+/).map(Number); }});')
                js.append(f'_lineIdx += {r_var};')
            else:
                js.append(f'const [{r_var}, {c_var}] = lines[{line_idx}].trim().split(/\\s+/).map(Number);')
                js.append(f'const {mat_var} = lines.slice({line_idx + 1}, {line_idx + 1} + {r_var}).map(function(l) {{ return l.trim().split(/\\s+/).map(Number); }});')
            cp_lines.append(f'long long {r_var}, {c_var};')
            cp_lines.append(f'cin >> {r_var} >> {c_var};')
            cp_lines.append(f'vector<vector<long long>> {mat_var}({r_var}, vector<long long>({c_var}));')
            cp_lines.append(f'for (long long i = 0; i < {r_var}; i++)')
            cp_lines.append(f'    for (long long j = 0; j < {c_var}; j++) cin >> {mat_var}[i][j];')
            line_idx += 1

        elif kind == 'edges':
            n_var, m_var, edges_var, weighted = _unpack_edges(names)
            extra_cpp_headers.add('#include <vector>')
            if not weighted:
                extra_cpp_headers.add('#include <utility>')
            py.append(f'{n_var}, {m_var} = map(int, input().split())')
            py.append(f'{edges_var} = [tuple(map(int, input().split())) for _ in range({m_var})]')
            if has_dynamic_offset:
                js.append(f'const [{n_var}, {m_var}] = lines[_lineIdx++].trim().split(/\\s+/).map(Number);')
                js.append(f'const {edges_var} = lines.slice(_lineIdx, _lineIdx + {m_var}).map(function(l) {{ return l.trim().split(/\\s+/).map(Number); }});')
                js.append(f'_lineIdx += {m_var};')
            else:
                js.append(f'const [{n_var}, {m_var}] = lines[{line_idx}].trim().split(/\\s+/).map(Number);')
                js.append(f'const {edges_var} = lines.slice({line_idx + 1}, {line_idx + 1} + {m_var}).map(function(l) {{ return l.trim().split(/\\s+/).map(Number); }});')
            cp_lines.append(f'long long {n_var}, {m_var};')
            cp_lines.append(f'cin >> {n_var} >> {m_var};')
            if weighted:
                cp_lines.append(f'vector<vector<long long>> {edges_var}({m_var}, vector<long long>(3));')
                cp_lines.append(f'for (long long i = 0; i < {m_var}; i++) cin >> {edges_var}[i][0] >> {edges_var}[i][1] >> {edges_var}[i][2];')
            else:
                cp_lines.append(f'vector<pair<long long, long long>> {edges_var}({m_var});')
                cp_lines.append(f'for (long long i = 0; i < {m_var}; i++) cin >> {edges_var}[i].first >> {edges_var}[i].second;')
            line_idx += 1

        elif kind == 'words':
            count_var, list_var = _unpack_words(names)
            extra_cpp_headers.add('#include <vector>')
            if count_var is None:
                py.append(f'{list_var} = input().split()')
                js.append(f'const {list_var} = (lines[{idx_expr}] || "").trim().split(/\\s+/).filter(Boolean);')
                if has_dynamic_offset:
                    js.append('_lineIdx += 1;')
                extra_cpp_headers.add('#include <sstream>')
                cp_lines.append(f'string _line_{list_var};')
                cp_lines.append(f'getline(cin >> ws, _line_{list_var});')
                cp_lines.append(f'istringstream _iss_{list_var}(_line_{list_var});')
                cp_lines.append(f'vector<string> {list_var};')
                cp_lines.append(f'string _w_{list_var};')
                cp_lines.append(f'while (_iss_{list_var} >> _w_{list_var}) {list_var}.push_back(_w_{list_var});')
                line_idx += 1
            else:
                py.append(f'{count_var} = int(input())')
                py.append(f'{list_var} = [input().strip() for _ in range({count_var})]')
                if has_dynamic_offset:
                    js.append(f'const {count_var} = parseInt(lines[_lineIdx++], 10);')
                    js.append(f'const {list_var} = lines.slice(_lineIdx, _lineIdx + {count_var}).map(function(l) {{ return l.trim(); }});')
                    js.append(f'_lineIdx += {count_var};')
                else:
                    js.append(f'const {count_var} = parseInt(lines[{line_idx}], 10);')
                    js.append(f'const {list_var} = lines.slice({line_idx + 1}, {line_idx + 1} + {count_var}).map(function(l) {{ return l.trim(); }});')
                cp_lines.append(f'long long {count_var};')
                cp_lines.append(f'cin >> {count_var};')
                cp_lines.append(f'vector<string> {list_var}({count_var});')
                cp_lines.append(f'for (long long i = 0; i < {count_var}; i++) cin >> {list_var}[i];')
                line_idx += 1

        else:
            raise ValueError(f'unknown read kind {kind}')

    py.append('')
    js.append('')
    py.append('# Write your code below. Use print(...) to show your answer.')
    js.append('// Write your code below. Use console.log(...) to show your answer.')

    cp = ['#include <iostream>', '#include <string>'] + sorted(extra_cpp_headers) + [
        'using namespace std;',
        '',
        'int main() {',
    ]
    if hint:
        cp.append(f'    // {hint}')
    cp += ['    ' + l for l in cp_lines]
    if cp_lines:
        cp.append('')
    cp += ['    // Write your code below. Use cout << ... << endl; to show your answer.', '', '    return 0;', '}']
    return {'python': '\n'.join(py) + '\n', 'javascript': '\n'.join(js) + '\n', 'cpp': '\n'.join(cp) + '\n'}


# ---------------------------------------------------------------- running
def sh(cmd, inp=None, cwd=None):
    return subprocess.run(cmd, input=inp, capture_output=True, text=True, timeout=TIMEOUT, cwd=cwd)


def compat_errors(slug, sols, st, brute=None):
    errs = []
    py_checks = [('python solution', sols['python']), ('python starter', st['python'])]
    if brute is not None:
        py_checks.append(('brute solution', brute))
    for name, code in py_checks:
        try:
            ast.parse(code, feature_version=(3, 8))
        except SyntaxError as e:
            errs.append(f'{slug}: {name} not valid Python 3.8: {e}')
    for name, code in (('js solution', sols['javascript']), ('js starter', st['javascript'])):
        for pat in (r'\?\.', r'\?\?', r'replaceAll\(', r'\.at\(', r'Object\.hasOwn'):
            if re.search(pat, code):
                errs.append(f'{slug}: {name} uses a feature missing in Node 12 ({pat})')
    return errs


def verify(p, tmp):
    slug, errs = p['slug'], []
    sols = p['solutions']
    st = p.get('starters_override') or starters(p)
    if p.get('starters_override'):
        missing = [k for k in ('python', 'javascript', 'cpp') if k not in st]
        if missing:
            return None, st, 0.0, [f'{slug}: starters_override missing keys: {missing}']
    brute = p.get('brute')
    errs += compat_errors(slug, sols, st, brute=brute)

    d = os.path.join(tmp, slug)
    os.makedirs(d)
    with open(f'{d}/s.py', 'w', encoding='utf8') as f:
        f.write(sols['python'])
    with open(f'{d}/s.js', 'w', encoding='utf8') as f:
        f.write(sols['javascript'])
    with open(f'{d}/s.cpp', 'w', encoding='utf8') as f:
        f.write(sols['cpp'])

    c = sh(['g++', '-std=c++17', '-O2', '-Wall', '-o', f'{d}/s', f'{d}/s.cpp'])
    if c.returncode:
        return None, st, 0.0, [f'{slug}: C++ solution does not compile:\n{c.stderr}']

    for ext, code in (('js', st['javascript']), ('py', st['python']), ('cpp', st['cpp'])):
        with open(f'{d}/st.{ext}', 'w', encoding='utf8') as f:
            f.write(code)
    if sh(['node', '--check', f'{d}/st.js']).returncode:
        errs.append(f'{slug}: JS starter has a syntax error')
    if sh(['g++', '-std=c++17', '-fsyntax-only', f'{d}/st.cpp']).returncode:
        errs.append(f'{slug}: C++ starter does not compile')

    results = []
    max_time = 0.0
    for n, inp in enumerate(p['tests'], 1):
        outs = {}
        for lang, cmd in (('python', ['python3', f'{d}/s.py']), ('javascript', ['node', f'{d}/s.js']), ('cpp', [f'{d}/s'])):
            t0 = time.perf_counter()
            try:
                r = sh(cmd, inp)
                elapsed = time.perf_counter() - t0
                max_time = max(max_time, elapsed)
                if r.returncode:
                    errs.append(f'{slug} test {n}: {lang} exited {r.returncode}: {r.stderr[:200]}')
                if lang == 'python' and elapsed > MAX_PY_TIME:
                    errs.append(f'{slug} test {n}: python reference took {elapsed:.2f}s (> {MAX_PY_TIME:.2f}s limit)')
                outs[lang] = norm(r.stdout)
            except subprocess.TimeoutExpired:
                elapsed = time.perf_counter() - t0
                max_time = max(max_time, elapsed)
                errs.append(f'{slug} test {n}: {lang} timed out')
                outs[lang] = None
        if len({v for v in outs.values()}) != 1:
            errs.append(f'{slug} test {n}: languages DISAGREE on input {inp!r}: {outs}')
        results.append(outs['python'])

    if brute is not None and p['tests']:
        brute_path = f'{d}/brute.py'
        with open(brute_path, 'w', encoding='utf8') as f:
            f.write(brute)
        large_inp = max(p['tests'], key=len)
        t0 = time.perf_counter()
        try:
            r = sh(['python3', brute_path], large_inp)
            elapsed = time.perf_counter() - t0
            if r.returncode:
                errs.append(f'{slug}: brute solution exited {r.returncode} in {elapsed:.2f}s: {r.stderr[:200]}')
            else:
                errs.append(f'{slug}: brute solution finished in {elapsed:.2f}s (must exceed {TIMEOUT}s on the large test)')
        except subprocess.TimeoutExpired:
            pass

    return results, st, max_time, errs


def build_problem(p, batch, order, results, st):
    sample_n = p.get('samples', 2)
    tests = [{'order': i + 1, 'input': inp, 'output': results[i], 'is_sample': i < sample_n} for i, inp in enumerate(p['tests'])]
    examples = []
    for i in range(min(sample_n, len(tests))):
        ex = {'input': tests[i]['input'], 'output': tests[i]['output']}
        if i == 0 and p.get('explain'):
            ex['explanation'] = p['explain']
        examples.append(ex)
    item = {
        'base_slug': p['slug'],
        'title': p['title'],
        'chapter': p['chapter'],
        'stage': p['stage'],
        'display_order': order,
        'difficulty': p['difficulty'],
        'challenge_level': p['tier'],
        'xp_reward': p['xp'],
        'tag_slugs': p['tags'],
        'description': p['statement'],
        'input_format': p['in_fmt'],
        'output_format': p['out_fmt'],
        'constraints': p['constraints'],
        'examples': examples,
        'starters': st,
        'test_cases': tests,
    }
    if p.get('time_limits'):
        item['time_limits'] = p['time_limits']
    return item


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    check = '--check' in sys.argv
    if not args:
        sys.exit(__doc__)
    batch, problems = load_specs(os.path.abspath(args[0]))
    for tool in ('g++', 'node', 'python3'):
        if not shutil.which(tool):
            sys.exit(f'missing tool: {tool}')
    out, all_errs = [], []
    seen = set()
    with tempfile.TemporaryDirectory() as tmp:
        for p in problems:
            if p['slug'] in seen:
                all_errs.append(f"duplicate slug {p['slug']}")
            seen.add(p['slug'])
            results, st, max_time, errs = verify(p, tmp)
            all_errs += errs
            if results is not None and not errs:
                out.append(build_problem(p, batch, p['order'], results, st))
            print(f"{'OK   ' if not errs else 'FAIL '}{p['slug']:32s} (slowest: {max_time:.3f}s)")
    if all_errs:
        print('\n'.join(['', 'ERRORS:'] + all_errs))
        sys.exit(1)
    path = os.path.join(OUT_DIR, f'{batch}.json')
    text = json.dumps(out, indent=2, ensure_ascii=False) + '\n'
    if check:
        if not os.path.exists(path) or open(path, encoding='utf8').read() != text:
            sys.exit(f'{path} is out of date: run build.py without --check and commit the result')
        print(f'{len(out)} challenges verified, JSON is up to date')
    else:
        os.makedirs(OUT_DIR, exist_ok=True)
        with open(path, 'w', encoding='utf8') as f:
            f.write(text)
        print(f'\nwrote {path} ({len(out)} challenges)')


if __name__ == '__main__':
    main()
