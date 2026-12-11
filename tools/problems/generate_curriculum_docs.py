#!/usr/bin/env python3
"""
Generate docs/curriculum.md from committed curriculum chapters and challenge batch JSONs.

Usage:
  python tools/problems/generate_curriculum_docs.py
  python tools/problems/generate_curriculum_docs.py --check
"""
import json
import pathlib
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[2]
DATA_DIR = REPO_ROOT / 'backend' / 'apps' / 'problems' / 'data'
CHAPTERS_FILE = DATA_DIR / 'chapters.json'
CHALLENGES_DIR = DATA_DIR / 'challenges'
OUTPUT_DOC = REPO_ROOT / 'docs' / 'curriculum.md'

STAGE_TITLES = {
    'beginner': 'Beginner Stage',
    'intermediate': 'Intermediate Stage',
    'expert': 'Expert Stage',
}

LEVEL_TABLE = [
    (1, 'Apprentice', '0 XP', 'Starting level'),
    (2, 'Junior Coder', '150 XP', 'After chapter b03 (15 challenges)'),
    (3, 'Practitioner', '300 XP', 'Tier 1 complete (after b05)'),
    (4, 'Specialist', '825 XP', 'Beginner stage complete (after b10)'),
    (5, 'Architect', '1,750 XP', 'After chapter i05'),
    (6, 'Grandmaster', '3,050 XP', 'Intermediate stage complete (after i10)'),
    (7, 'Legend', '5,500 XP', 'After chapter e05'),
]


def build_markdown() -> str:
    chapters = json.loads(CHAPTERS_FILE.read_text(encoding='utf-8'))
    batch_files = sorted(CHALLENGES_DIR.glob('batch*.json'))
    challenges = []
    for batch_file in batch_files:
        challenges.extend(json.loads(batch_file.read_text(encoding='utf-8')))

    challenges.sort(key=lambda c: c['display_order'])
    by_chapter = {}
    for ch in challenges:
        by_chapter.setdefault(ch['chapter'], []).append(ch)

    unique_tests = sum(len(c['test_cases']) for c in challenges)
    total_xp = sum(c['xp_reward'] for c in challenges)

    lines = [
        '# SkillForge 150 Curriculum Catalog',
        '',
        '> Generated automatically from [`chapters.json`](../backend/apps/problems/data/chapters.json) '
        'and [`backend/apps/problems/data/challenges/`](../backend/apps/problems/data/challenges/). '
        'Do not edit manually; run `python tools/problems/generate_curriculum_docs.py`.',
        '',
        '## Overview',
        '',
        f'- **Unique Challenges:** {len(challenges)} (implemented identically across **Python 3.8**, **JavaScript Node 12**, and **C++17** = **{len(challenges) * 3} problem rows**)',
        f'- **Chapters:** {len(chapters)} ({len(chapters) // 3} per stage, 5 challenges per chapter)',
        f'- **Test Cases:** {unique_tests} unique test cases ({unique_tests * 3:,} total database `TestCase` rows across all 3 tracks)',
        f'- **Total Track XP:** {total_xp:,} XP per language track',
        '',
        '## Progression Levels',
        '',
        '| Level | Title | Minimum XP | Milestone Reached |',
        '|:---:|---|---:|---|',
    ]
    for lvl, name, min_xp, note in LEVEL_TABLE:
        lines.append(f'| {lvl} | {name} | {min_xp} | {note} |')

    lines += ['', '## Chapters & Challenges', '']

    cumulative_xp = 0
    current_stage = None
    for chapter in chapters:
        stage = chapter['stage']
        if stage != current_stage:
            current_stage = stage
            lines.append(f"### {STAGE_TITLES.get(stage, stage.title())}")
            lines.append('')

        ch_list = by_chapter.get(chapter['slug'], [])
        cumulative_xp += sum(c['xp_reward'] for c in ch_list)

        lines.append(
            f"#### Chapter {chapter['order']:02d}: {chapter['title']} "
            f"(`{chapter['slug']}` — Tier {chapter['challenge_level']}, "
            f"{chapter['xp_reward']} XP/challenge, {cumulative_xp:,} cumulative XP)"
        )
        lines.append('')
        if chapter.get('summary'):
            lines.append(f"*{chapter['summary']}*")
            lines.append('')

        lines.append('| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |')
        lines.append('|:---:|---|---|---|---:|---:|---|')
        for item in ch_list:
            tags = ', '.join(f"`{t}`" for t in item.get('tag_slugs', []))
            lines.append(
                f"| {item['display_order']} | {item['title']} | `{item['base_slug']}` | "
                f"{item['difficulty']} | {item['xp_reward']} | {len(item['test_cases'])} | {tags} |"
            )
        lines.append('')

    return '\n'.join(lines).rstrip() + '\n'


def main() -> int:
    rendered = build_markdown()
    if '--check' in sys.argv:
        if not OUTPUT_DOC.exists() or OUTPUT_DOC.read_text(encoding='utf-8') != rendered:
            sys.stderr.write(f'{OUTPUT_DOC} is out of date. Run generate_curriculum_docs.py.\n')
            return 1
        print(f'{OUTPUT_DOC} is up to date.')
        return 0

    OUTPUT_DOC.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_DOC.write_text(rendered, encoding='utf-8')
    print(f'Wrote {OUTPUT_DOC}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
