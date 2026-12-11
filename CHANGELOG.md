# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.2.0] - 2026-12-11

### Breaking Changes
- **Replaced legacy problem set:** Removed the old 100-challenge (`seed_problems`, `level1.py`–`level5.py`, `catalog.py`, `DifficultyXPConfig`) catalog and replaced it via `seed_challenges --replace --yes` with a structured 150-challenge curriculum across 30 chapters and 3 tracks (450 `Problem` rows).
- **Rebalanced XP and Mastery Levels:** Updated level thresholds (`0 / 150 / 300 / 825 / 1,750 / 3,050 / 5,500 XP`), problem XP rewards (`10–150 XP`, totaling `8,725 XP` per track), and achievement thresholds.

### Added
- **Curriculum Data Model & Ordering:** Added `Chapter`, `Problem.chapter`, `Problem.display_order`, `Problem.base_slug`, blank-input `TestCase.input_data` support, and migrations with `base_slug` backfill.
- **150 Verified Challenges (`batch01`–`batch06`):** Authored 50 Beginner (`b01`–`b10`), 50 Intermediate (`i01`–`i10`), and 50 Expert (`e01`–`e10`) challenges with 930 unique test cases (2,790 `TestCase` rows across Python, JavaScript, and C++), including large performance tests and brute-force separation checks in Tier 5.
- **Cross-Language Toolchain & CI (`tools/problems`):** Added `build.py` verifying Python 3.8, Node 12, and C++17 parity and runtime limits, `outline.json`, `test_build.py`, `generate_curriculum_docs.py` + `docs/curriculum.md`, and the `verify-challenges` GitHub Actions job.
- **Learner Roadmap & I/O Guide:** Added `GET /api/v1/problems/chapters/?track=...`, prev/next/sibling links on problem detail, public `/learn/:track` RoadmapPage, `/guide/input-output` switcher guide, stage labels helper (`tiers.js`), and `localStorage`-backed track-first `ProblemsPage`.
- **Chapter Help Videos:** Added `ChapterVideo` model/admin, `parse_youtube_url`, `import_chapter_videos` command, 58-row `backend/data/chapter_videos.csv` template, `help_videos` serialization, throttled broken-link reporting endpoint, and `HelpVideosButton` modal UI.
- **New Achievements:** Added **Chapter Complete** and **Track Master** achievements in `seed_achievements` and the achievement engine.

### Changed
- Renamed legacy "Master" stage references to "Expert" across dashboard APIs and frontend views.
- Updated `DevFallbackEngine` and `Judge0Engine` to handle empty-stdin zero-input beginner problems cleanly.
- Updated `README.md` and `docs/architecture.md` for SkillForge v1.2.0.

## [1.1.0] - 2026-09-19

### Security
- Disabled DevFallbackEngine in production mode
- Fixed AUTH_COOKIE_SECURE flag placement in SIMPLE_JWT settings
- Added URL sanitization to prevent XSS via portfolio social links
- Added rate limiting (10/min) on authentication endpoints
- Blacklisted outstanding JWT tokens on password change
- Removed hardcoded fallback passwords from production Docker Compose
- Protected OpenAPI/Swagger docs behind DEBUG flag
- Fixed Nginx add_header inheritance trap and added CSP headers

### Fixed
- Empty test cases no longer auto-award ACCEPTED verdict
- Health check endpoint returns HTTP 503 when database or Redis is disconnected
- Fixed IntegrityError on concurrent profile updates
- Fixed email normalization inconsistency in user registration
- Fixed frontend SPA routing in production Nginx (try_files)
- Fixed 401 refresh token race condition in Axios interceptor
- Fixed memory leak from setInterval polling in ProblemDetailPage
- Fixed Spinner component ignoring size prop

### Performance
- Rewrote dashboard selectors from 150+ queries to ~5 grouped aggregations
- Fixed admin analytics N+1 milestone count query
- Implemented bulk_create for submission results
- Added Celery task time_limit (120s) and soft_time_limit (90s)
- Cached level requirements for 24 hours
- Set CONN_MAX_AGE=600 for persistent DB connections
- Added React.lazy() code splitting for all route pages

### Added
- Monaco Editor integration replacing textarea in code challenges
- ErrorBoundary component with branded error recovery screen
- Toast notification system replacing window.alert() calls
- Centralized language detection utility (languageUtils.js)
- Structured LOGGING configuration for Django
- .dockerignore files for backend and frontend
- CONTRIBUTING.md, SECURITY.md, CHANGELOG.md
- GitHub issue templates and PR template
- Dependabot configuration

### Changed
- Memoized AuthContext value with useMemo/useCallback
- Added useAuth hook guard clause
- Moved migrations out of container entrypoint
- Enforced LF line endings for shell scripts in .gitattributes

## [1.0.0] - 2026-09-18

### Added
- Initial release of SkillForge platform
- Django 5.2 backend with 11 modular apps
- React 19 frontend with Tailwind CSS v4
- 300 curated algorithmic challenges across Python, JavaScript, and C++ tracks
- Judge0 CE sandboxed code execution with Celery task queue
- Gamified progression engine with XP, levels, streaks, and achievements
- Global leaderboard with dense ranking
- Guided engineering projects with milestone tracking
- Public developer portfolio with social sharing
- Enterprise admin backoffice with problem studio
- Docker Compose development and production stacks
- CI/CD pipeline with GitHub Actions
- 68 automated backend tests
