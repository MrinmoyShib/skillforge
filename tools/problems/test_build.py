"""Unit tests for tools/problems/build.py and curriculum metadata."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)

import build  # noqa: E402

REPO_ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
CHAPTERS_PATH = os.path.join(REPO_ROOT, 'backend', 'apps', 'problems', 'data', 'chapters.json')
OUTLINE_PATH = os.path.join(HERE, 'outline.json')
BATCH01_PATH = os.path.join(HERE, 'specs', 'batch01.py')


def test_norm_trims_trailing_whitespace_and_blank_lines():
    raw = "hello   \r\n  world\t \r\n\r\n\n"
    assert build.norm(raw) == "hello\n  world"
    assert build.norm("\r\n\r\n") == ""
    assert build.norm("a\n\nb   \n") == "a\n\nb"


def test_starters_covers_all_read_kinds():
    base = {'tier': 3, 'hint': ''}

    st_basic = build.starters({
        **base,
        'tier': 1,
        'hint': 'Read carefully',
        'read': [('int', 'n'), ('ints', ['a', 'b']), ('line', 's')],
    })
    assert 'int(input())' in st_basic['python']
    assert 'a, b = map(int, input().split())' in st_basic['python']
    assert 's = input()' in st_basic['python']
    assert 'lines[0]' in st_basic['javascript']
    assert 'lines[1]' in st_basic['javascript']
    assert 'lines[2]' in st_basic['javascript']
    assert 'getline(cin >> ws, s);' in st_basic['cpp']

    st_intlist = build.starters({**base, 'read': [('intlist', ['n', 'nums'])]})
    assert 'nums = list(map(int, input().split()))' in st_intlist['python']
    assert 'filter(Boolean).map(Number)' in st_intlist['javascript']
    assert '#include <vector>' in st_intlist['cpp']
    assert 'vector<long long> nums(n);' in st_intlist['cpp']

    st_matrix = build.starters({**base, 'read': [('matrix', ['r', 'c', 'grid'])]})
    assert 'grid = [list(map(int, input().split())) for _ in range(r)]' in st_matrix['python']
    assert 'lines.slice(1, 1 + r)' in st_matrix['javascript']
    assert 'vector<vector<long long>> grid(r, vector<long long>(c));' in st_matrix['cpp']

    st_edges = build.starters({**base, 'read': [('edges', ['n', 'm', 'edges'])]})
    assert 'edges = [tuple(map(int, input().split())) for _ in range(m)]' in st_edges['python']
    assert 'lines.slice(1, 1 + m)' in st_edges['javascript']
    assert '#include <utility>' in st_edges['cpp']
    assert 'vector<pair<long long, long long>> edges(m);' in st_edges['cpp']

    st_words_line = build.starters({**base, 'read': [('words', 'words')]})
    assert 'words = input().split()' in st_words_line['python']
    assert 'filter(Boolean)' in st_words_line['javascript']
    assert '#include <sstream>' in st_words_line['cpp']
    assert 'vector<string> words;' in st_words_line['cpp']

    st_words_counted = build.starters({**base, 'read': [('words', ['n', 'words'])]})
    assert 'words = [input().strip() for _ in range(n)]' in st_words_counted['python']
    assert 'lines.slice(1, 1 + n)' in st_words_counted['javascript']
    assert 'vector<string> words(n);' in st_words_counted['cpp']


def test_compat_errors_checks_python38_and_node12():
    good_sols = {
        'python': 'n = int(input())\nprint(n)\n',
        'javascript': 'const x = 1;\nconsole.log(x);\n',
        'cpp': 'int main() { return 0; }\n',
    }
    good_st = {
        'python': 'n = int(input())\n',
        'javascript': 'const fs = require("fs");\n',
        'cpp': 'int main() { return 0; }\n',
    }
    assert build.compat_errors('ok-prob', good_sols, good_st) == []

    bad_py_sols = {**good_sols, 'python': 'x = 1\nmatch x:\n    case 1:\n        print(1)\n'}
    py_errs = build.compat_errors('py310-prob', bad_py_sols, good_st)
    assert any('not valid Python 3.8' in e for e in py_errs)

    for snippet in (
        'console.log(a?.b);',
        'console.log(a ?? 1);',
        'console.log("ab".replaceAll("a", "b"));',
        'console.log([1, 2].at(-1));',
        'console.log(Object.hasOwn({}, "a"));',
    ):
        bad_js_sols = {**good_sols, 'javascript': snippet}
        js_errs = build.compat_errors('node12-prob', bad_js_sols, good_st)
        assert len(js_errs) == 1
        assert 'missing in Node 12' in js_errs[0]


def test_build_problem_copies_optional_time_limits():
    spec = {
        'slug': 'sample-prob',
        'title': 'Sample',
        'chapter': 'b01-first-output',
        'stage': 'beginner',
        'tier': 1,
        'xp': 10,
        'difficulty': 'easy',
        'tags': ['basics'],
        'statement': 'Print 1.',
        'in_fmt': 'None',
        'out_fmt': '1',
        'constraints': 'None',
        'tests': ['', ''],
        'samples': 1,
        'explain': 'Just 1.',
        'time_limits': {'python': 4.0, 'javascript': 3.0, 'cpp': 2.0},
    }
    st = {'python': '', 'javascript': '', 'cpp': ''}
    built = build.build_problem(spec, 'batch01', 1, ['1', '1'], st)
    assert built['time_limits'] == {'python': 4.0, 'javascript': 3.0, 'cpp': 2.0}
    assert built['examples'] == [{'input': '', 'output': '1', 'explanation': 'Just 1.'}]

    del spec['time_limits']
    built_no_tl = build.build_problem(spec, 'batch01', 1, ['1', '1'], st)
    assert 'time_limits' not in built_no_tl


def test_curriculum_metadata_and_batch01_consistency():
    with open(CHAPTERS_PATH, encoding='utf8') as f:
        chapters = json.load(f)
    with open(OUTLINE_PATH, encoding='utf8') as f:
        outline = json.load(f)

    assert len(chapters) == 30
    assert [c['order'] for c in chapters] == list(range(1, 31))
    assert len(outline) == 150
    assert [o['global_order'] for o in outline] == list(range(1, 151))

    chapter_slugs = {c['slug'] for c in chapters}
    assert all(o['chapter'] in chapter_slugs for o in outline)
    assert sum(o['xp'] for o in outline) == 8725

    batch_name, problems = build.load_specs(BATCH01_PATH)
    assert batch_name == 'batch01'
    assert len(problems) == 25
    assert [p['order'] for p in problems] == list(range(1, 26))
