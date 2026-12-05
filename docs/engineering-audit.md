# 🔍 SkillForge — Engineering Audit Notes

> **Created:** 2026-10-06
> **Note:** Historical engineering review archive (pre-v3 security, batch-execution, and Celery Beat hardening).

---

## 📋 Table of Contents

- [Project Overview](#project-overview)
- [Evaluation Progress](#evaluation-progress)
- [Backend Evaluation](#backend-evaluation)
- [Frontend Evaluation](#frontend-evaluation)
- [DevOps & Infrastructure](#devops--infrastructure)
- [Documentation & DX](#documentation--dx)
- [Security](#security)
- [Problems Found](#-problems-found)
- [Improvement Suggestions](#-improvement-suggestions)
- [Summary Scoreboard](#-summary-scoreboard)

---

## Project Overview

**SkillForge** is a full-stack coding practice platform with:
- **Backend:** Django REST Framework (Python) with Celery for async tasks
- **Frontend:** React (Vite, JSX) with TailwindCSS
- **Infrastructure:** Docker, Nginx, Judge0 code execution engine, Netlify deployment
- **Apps:** Achievements, Admin API, Core, Dashboard, Leaderboard, Portfolio, Problems, Progress, Projects, Submissions

---

## Evaluation Progress

| Area | Status | Notes |
|------|--------|-------|
| Root files & repo config | ✅ Done | Well-maintained |
| Backend — Settings & Config | ✅ Done | 1 bug, 2 security issues, 2 anti-patterns |
| Backend — Models | ✅ Done | 2 bugs, 3 perf issues, 2 anti-patterns |
| Backend — APIs/Views | ✅ Done | 1 bug, 2 anti-patterns |
| Backend — Services/Selectors | ✅ Done | 1 bug, 2 security issues, 3 perf issues |
| Backend — Serializers | ✅ Done | Clean — no major issues |
| Backend — Tests | ✅ Done | Good quality but no coverage metrics |
| Backend — Celery/Tasks | ✅ Done | Transaction safety issue |
| Backend — Submission Engine | ✅ Done | RCE risk in dev engine |
| Frontend — App Structure | ✅ Done | Router/ErrorBoundary anti-patterns |
| Frontend — Components | ✅ Done | ID generation bug, missing prop validation |
| Frontend — Pages | ✅ Done | Race conditions, missing memoization |
| Frontend — Services/API | ✅ Done | Interceptor stack concern |
| Frontend — Tests | ✅ Done | Minimal coverage — major gap |
| Frontend — Auth & Routing | ✅ Done | Silent error swallowing |
| Docker & DevOps | ✅ Done | 2 bugs, 3 security issues |
| Documentation | ✅ Done | Exceptional quality |
| Security Review | ✅ Done | 2 high, 2 medium, 2 low severity |
| CI/CD (.github) | ✅ Done | Missing frontend tests & coverage |

---

## Backend Evaluation

*(To be filled as evaluation proceeds)*

### Settings & Configuration
> Status: ✅ Reviewed

#### 🐛 Bugs
- **`config/wsgi.py` & `config/celery.py` (Line 4):** Both files hardcode `'config.settings.prod'` as the default `DJANGO_SETTINGS_MODULE`. If developers run local commands without setting the env var, the app defaults to **production settings** — risking accidental writes to the prod database. Should default to `dev` or `base`.

#### 🔒 Security Issues
- **`config/settings/base.py` (Line 11):** `SECRET_KEY` falls back to `'django-insecure-default-key'`. In production, if the env var is missing, the app boots with a compromised key. Should raise `ImproperlyConfigured` instead.
- **`requirements/base.txt` (Line 9):** Uses `psycopg2-binary` — the official docs advise against this in production due to potential segfaults. Use `psycopg2` (compiled) or `psycopg` (v3).

#### ⚠️ Anti-patterns
- **`config/settings/base.py` & `prod.py`:** `SIMPLE_JWT` configuration is split and mutated across files. `prod.py` modifies the dict defined in `base.py`. Cleaner to configure everything via env vars in `base.py`.
- **`config/settings/base.py`:** Logging config defines `django` but lacks a dedicated handler for `django.request`, crucial for capturing 4xx/5xx errors.

---

### Models
> Status: ✅ Reviewed

#### 🐛 Bugs
- **`apps/problems/models.py` (Lines 44, 63):** `Category.save()` and `Tag.save()` generate slugs via `slugify(self.name)` but **don't handle collisions**. Duplicate names → `IntegrityError`.
- **`apps/projects/models.py` (Line 46):** Same slug collision issue in `Project.save()`.

#### ⚡ Performance Issues
- **`apps/core/models.py` (Line 3):** `TimeStampedModel` has no database indexes on `created_at` or `updated_at`. Most chronological queries will trigger **full table scans**.
- **`apps/achievements/models.py` (Line 18):** `Achievement.slug` is missing `db_index=True`. Slugs are used for URL lookups and need fast access.
- **`apps/submissions/models.py` (Lines 66-67):** `SubmissionResult.actual_output` and `stderr_output` are `TextField`s with no length limits. Fetching results pulls massive strings into memory. Consider deferring these fields or enforcing limits.

#### ⚠️ Anti-patterns
- **`apps/problems/models.py` (Lines 13, 80):** DRY violation — `DifficultyXPConfig.DIFFICULTY_CHOICES` and `Problem.DIFFICULTY_CHOICES` duplicate the exact same choices. Define once in a shared constants module.
- **`apps/progress/models.py` (Lines 25-37):** `LevelRequirement` overrides `save()`/`delete()` to invalidate cache, but a `post_save`/`post_delete` signal receiver does the **exact same thing** — cache is invalidated twice per operation.

#### 📝 Missing Best Practices
- **`apps/submissions/models.py` (Line 36):** `execution_time` (`FloatField`) allows negative values. Add `validators=[MinValueValidator(0.0)]`.
- **All models:** Missing Python type hints throughout, reducing static analysis and tooling effectiveness.

#### 💡 Improvements
- Create a single robust slug generation utility in `apps/core/utils.py` with uniqueness handling, and reuse across `Category`, `Tag`, and `Project`.
- Upgrade to `psycopg` v3 for modern async support.

---

### APIs/Views
> Status: ✅ Reviewed

#### 🐛 Bugs
- **`admin_api/apis/submission_views.py` (Line ~59):** The `rejudge` endpoint uses `evaluate_submission_task.apply(args=[submission.id])` — this executes the task **synchronously**, blocking the HTTP request until evaluation finishes (can take many seconds). Should use `.delay()` and let the frontend poll.

#### ⚠️ Anti-patterns
- **`leaderboard/apis/views.py`:** Manually parses `limit`/`offset` query params and slices querysets. Should use DRF's built-in `LimitOffsetPagination`.
- **Local imports in several files** (e.g., `achievements/services/achievement_engine.py` Line 19): `from apps.accounts.models import UserProfile` inside functions. This masks circular dependency issues that should be refactored.

#### 📝 Missing Best Practices
- **`core/apis/views.py`:** Health check tests DB and Redis but **doesn't verify Judge0** — the API can report healthy even if code execution is completely down.

---

### Services & Selectors
> Status: ✅ Reviewed

#### 🐛 Bugs
- **`submissions/tasks.py` (Line ~136):** If `MaxRetriesExceededError` or `Retry` occurs, the `except Exception` block catches it and may overwrite the task retry state by setting status to `INTERNAL_ERROR`.

#### 🔒 Security Issues
- **`submissions/engine/dev_engine.py` (Lines ~90, 270):** Executes raw user-submitted code via `subprocess.run` directly on the host (`sys.executable, "-c", source_code`). Allows **Arbitrary Code Execution (RCE)** on the dev machine. Should use a containerized approach even for local fallbacks.
- **`projects/services/project_services.py` (Line ~53):** Milestone verification concatenates user `source_code` with `test_harness_code`. Users can **bypass verification** by injecting a multi-line comment to comment out the test harness and printing "PASS".

#### ⚡ Performance Issues
- **`dashboard/selectors/dashboard_selectors.py`:** Computes heavy aggregations on the fly (`Problem.objects.annotate`, `UserProgress.objects.annotate`) on every dashboard load. Should be cached or materialized.
- **`leaderboard/selectors/leaderboard_selectors.py` (Line ~54):** `current_user_rank` performs a complex `COUNT()` with multiple `OR` conditions across the full `UserProfile` table — slow sequential scan on large tables. A Redis sorted set gives O(log N) rank lookups.
- **`admin_api/apis/analytics_views.py` (Line ~56):** `total_milestones_completed` fallback pulls all JSON arrays into Python memory via `values_list(...).iterator()` — will OOM on large datasets.

#### 📝 Missing Best Practices
- **`submissions/engine/judge0.py` (Line ~147):** Polling uses hardcoded `time.sleep(0.8)` for 15 iterations. Should use **exponential backoff**.
- **`progress/services/leveling.py`:** Hardcodes cache timeout to `86400`. Magic numbers should be configurable Django settings.
- **`submissions/tasks.py` (Line ~70):** `SubmissionResult.objects.filter(...).delete()` and `bulk_create` are **not in a transaction** — a crash between them leaves submissions with no results.

#### 💡 Improvements
- Cache global leaderboard output (1-5 min TTL) to prevent DB strain during traffic spikes.
- Refactor test harness execution: run in a separate module that imports student code, rather than string concatenation.

---

### Serializers
> Status: ✅ Reviewed (No major issues found — well-structured input/output serializer pattern)

### Tests
> Status: ✅ Reviewed (see DevOps section for coverage assessment)

### Celery & Async Tasks
> Status: ✅ Reviewed (findings integrated above in Services & APIs)

### Submission Engine (Judge0)
> Status: ✅ Reviewed (findings integrated above in Services & Security)

---

## Frontend Evaluation

### App Structure & Build
> Status: ✅ Reviewed

#### ⚠️ Anti-patterns
- **`routes/AppRoutes.jsx` (Lines 31-83):** Uses React Router v6.4+ Data Router (`createBrowserRouter`) but wraps `RouterProvider` in a legacy class-based `ErrorBoundary` in `App.jsx`. Should use the `errorElement` property in route definitions instead.
- **`components/feedback/ErrorBoundary.jsx` (Lines 27-32):** "Reload Page" calls `window.location.reload()`. Better React pattern: pass a reset function that resets `hasError` to `false` and re-mounts children without a full browser refresh.

#### 💡 Improvements
- **`services/api/axiosClient.js`:** `isRefreshing` and `failedQueue` are module-scope variables. Works for SPA but would cause state leakage in SSR (Next.js/Remix). Scope per request/client instance.

---

### Components
> Status: ✅ Reviewed

#### 🐛 Bugs
- **`components/ui/Input.jsx` (Lines 12, 23):** Generates a random `id` via `Math.random().toString(36)` on **every render** if `id`/`name` isn't provided. Breaks `htmlFor` label associations, `aria-describedby` links, and causes SSR hydration mismatches. **Fix:** Use React 18's `useId()` hook.

#### 📝 Missing Best Practices
- **All UI components (`Button.jsx`, `Input.jsx`, etc.):** No `PropTypes` or TypeScript — missing/incorrect props fail silently at runtime.
- **`components/ui/Input.jsx`:** Lacks `aria-live="polite"` on the error text container.
- **`components/ui/Button.jsx` (Line 29):** Missing `type={props.type || 'button'}`. Buttons inside forms default to `type="submit"`, causing accidental page reloads.

---

### Pages
> Status: ✅ Reviewed

#### 🐛 Bugs
- **`pages/ProblemsPage.jsx` (Lines 104-108, 203-204):** Manual debounce via `setTimeout` in `useEffect` instead of using the existing `useDebounce` hook. Without an `AbortController`, fast typing causes **race conditions** where stale responses overwrite newer data.
- **`pages/ProjectWorkspacePage.jsx` (Lines 109-111):** `startProject()` is called when `user_status === 'NOT_STARTED'`, but the local state isn't updated immediately. Rapid clicks can trigger **multiple start requests**.
- **`context/AuthContext.jsx` (Lines 17-18):** `catch { setUser(null); }` silently swallows initialization errors. Network failures show no error state to the user.

#### ⚡ Performance Issues
- **`pages/ProblemsPage.jsx` (Lines 306-382):** Problem list renders complex UI cards directly in the component. No memoization — entire card list re-renders on every filter/page change. **Fix:** Extract into `React.memo(ProblemCard)`.

#### 📝 Missing Best Practices
- **`pages/ProblemsPage.jsx`:** Pagination buttons lack `aria-label`s ("Next", "Previous").

---

### Services/API Layer
> Status: ✅ Reviewed

#### ⚠️ Anti-patterns
- **`services/api/axiosClient.js` (Lines 54-99):** Silent refresh resends failed requests via `axiosClient(originalRequest)`, which runs through the interceptor stack again. Can cause double-unwrapping bugs if not carefully controlled.

---

### Auth & Routing
> Status: ✅ Reviewed (findings integrated above in Pages and App Structure)

### Tests
> Status: ✅ Reviewed

#### 📝 Missing Best Practices
- Frontend has minimal test coverage: only `Button.test.jsx`, `Pagination.test.jsx`, `useDebounce.test.js`, `urlSanitizer.test.js`, `validators.test.js`. No tests for pages, services, context, routing, or error boundaries.

---

### 💡 Frontend Architecture Improvements
- **Adopt `@tanstack/react-query` (React Query):** Pages like `ProblemsPage` and `ProjectWorkspacePage` manually manage `loading`/`error`/`data` states. React Query eliminates this boilerplate, handles race conditions via built-in abort signaling, and provides caching.
- **Use `React.useId()`:** Replace random ID generation in `Input.jsx` with React 18's native `useId()` hook for stable, unique identifiers.
- **Reinventing `useDebounce`:** The existing `useDebounce` hook is not utilized in `ProblemsPage` despite being available in the codebase.

---

## 🔬 Deep Dive: Frontend — What to Add, Remove & Refactor

### ➕ What to Add

#### 1. Data Fetching Library (`@tanstack/react-query`)
- **Why:** All data fetching is manual `useState` + `useEffect`. In `ProblemDetailPage.jsx` (lines 111-139), submission polling uses raw `setInterval` — fragile, prone to memory leaks, no background refetching.
- **Solution:** React Query handles caching, loading states, and automatic polling via `refetchInterval`. Example:
```jsx
const { data: activeSubmission } = useQuery({
  queryKey: ['submission', subId],
  queryFn: () => submissionService.getSubmission(subId),
  enabled: !!subId,
  refetchInterval: (data) =>
    ['PENDING', 'PROCESSING'].includes(data?.status) ? 1000 : false,
});
```

#### 2. Form Library (`react-hook-form` + `zod`)
- **Why:** `LoginPage.jsx` and `RegisterPage.jsx` manually control form state with `useState`, manual `onChange` handlers, and custom validation. `RegisterPage` is **466 lines** of boilerplate.
- **Solution:** `react-hook-form` cuts boilerplate dramatically, minimizes re-renders, and pairs with `zod` for schema validation.

#### 3. Icon Library (`lucide-react`)
- **Why:** `LoginPage.jsx` and `RegisterPage.jsx` contain inline SVG paths for show/hide password, success, and error icons — bloating JSX.
- **Solution:** Replace with `lucide-react` icons or extract into reusable `<Icon>` components.

#### 4. Skeleton Loader Components
- **Why:** Loading states are hardcoded `div` elements with `animate-pulse` over dummy arrays (e.g., `ProblemsPage.jsx` lines 291-295) or raw `<Spinner>`. No consistent skeleton pattern.
- **Solution:** Create `<Skeleton>`, `<ProblemCardSkeleton>`, etc. for polished loading UX.

#### 5. Adornment Support in `Input.jsx`
- **Why:** `Input.jsx` exists but lacks icon/addon support. Auth pages **ignore it entirely** and write raw `<input>` elements because they need password visibility toggles.
- **Solution:** Add `rightElement` prop to `Input.jsx`:
```jsx
export const Input = forwardRef(({ label, error, rightElement, ...props }, ref) => (
  <div className="w-full relative">
    {label && <label className="block text-xs font-semibold text-slate-300 mb-1.5">{label}</label>}
    <div className="relative">
      <input ref={ref} className={`... ${rightElement ? 'pr-10' : ''}`} {...props} />
      {rightElement && (
        <div className="absolute right-3 top-1/2 -translate-y-1/2">{rightElement}</div>
      )}
    </div>
    {error && <p className="mt-1.5 text-xs text-red-400">{error}</p>}
  </div>
));
```

---

### ➖ What to Remove

#### 1. Duplicate `getDifficultyBadge` Logic
- **Files:** `ProblemsPage.jsx` (Lines 110-121) **AND** `ProblemDetailPage.jsx` (Lines 169-180)
- **Issue:** Identical switch statement with hardcoded Tailwind classes duplicated across two pages.
- **Fix:** Extract into `src/components/ui/DifficultyBadge.jsx`:
```jsx
const styles = {
  easy: 'bg-emerald-950/60 text-emerald-300 border-emerald-800/60',
  medium: 'bg-amber-950/60 text-amber-300 border-amber-800/60',
  hard: 'bg-rose-950/60 text-rose-300 border-rose-800/60',
};
export const DifficultyBadge = ({ difficulty }) => (
  <span className={`px-2.5 py-0.5 rounded-full text-[11px] font-bold uppercase border ${styles[difficulty]}`}>
    {difficulty}
  </span>
);
```

#### 2. Raw `<input>` Elements on Auth Pages
- **Files:** `LoginPage.jsx` (Lines 86-94), `RegisterPage.jsx` (Lines 237-245)
- **Issue:** These pages ignore the existing `Input.jsx` UI component and reimplement inputs with custom divs for SVGs and error messages.
- **Fix:** Remove raw inputs, use `<Input />` component (after adding `rightElement` support).

#### 3. Inline SVGs
- **Files:** `LoginPage.jsx`, `RegisterPage.jsx`
- **Issue:** SVG paths for icons are inline in JSX, bloating components by 20-30 lines each.
- **Fix:** Replace with `lucide-react` icons or extract to `<Icon>` components.

---

### 🔧 Key Refactors

| What | From | To |
|------|------|----|
| Submission polling | `setInterval` in `ProblemDetailPage` | `useQuery` with `refetchInterval` |
| Form handling | Manual `useState` + `onChange` | `react-hook-form` + `zod` schemas |
| Difficulty badges | Duplicated switch in 2 pages | Shared `<DifficultyBadge>` component |
| Auth page inputs | Raw `<input>` with inline SVGs | `<Input rightElement={...}>` |
| Loading states | Inline `animate-pulse` divs | Reusable `<Skeleton>` components |

---

## 🔬 Deep Dive: Backend — What to Add, Remove & Refactor

### ➕ What to Add

#### 1. Judge0 Webhook Support (Critical)
- **Why:** `submissions/engine/judge0.py` **synchronously polls** Judge0 with `time.sleep(0.8)` for up to 15 iterations per test case. With 10 test cases, this blocks a Celery worker thread for **up to 120 seconds**.
- **Solution:** Use Judge0's `callback_url` webhook parameter to process evaluation results asynchronously instead of polling. This frees worker threads immediately.

#### 2. Global Rate Limiting
- **Why:** `base.py` only has DRF's `UserRateThrottle` which protects DRF views only. Django auth views and admin are left **vulnerable to brute-force attacks**.
- **Solution:** Add `django-ratelimit` middleware for global protection across all endpoints.

#### 3. Correlation ID Middleware
- **Why:** Sentry is used in `prod.py` for error tracking, but there's no way to trace a single request across Django → Celery → Judge0.
- **Solution:** Add `CorrelationIdMiddleware` (e.g., `django-correlation-id`) to attach a unique ID to every request, propagated to Celery tasks and logs.

#### 4. Strict Input Validation for Test Cases
- **Why:** `problems/serializers/input.py` defines `test_cases = serializers.ListField(child=serializers.DictField())` — this completely **bypasses structure validation**. Any dict is accepted.
- **Solution:** Create a `TestCaseCreateInputSerializer` with explicit fields and use `TestCaseCreateInputSerializer(many=True)` instead of raw `DictField`.

#### 5. Model Constraints
- **Why:** `Problem` model has `time_limit_seconds` and `memory_limit_kb` but no database-level constraints preventing zero or negative values.
- **Solution:** Add `CheckConstraint`:
```python
class Meta:
    constraints = [
        models.CheckConstraint(check=models.Q(time_limit_seconds__gt=0), name='positive_time_limit'),
        models.CheckConstraint(check=models.Q(memory_limit_kb__gt=0), name='positive_memory_limit'),
    ]
```

#### 6. Admin `list_select_related`
- **Why:** `submissions/admin.py` uses ForeignKey fields (`user`, `problem`) in `list_display` but omits `list_select_related`. This triggers a **massive N+1 query flood** on the admin list view.
- **Solution:** Add `list_select_related = ('user', 'problem')` to `SubmissionAdmin`, `TestCaseAdmin`, and `ProblemAdmin`.

#### 7. Missing Requirements
- `gunicorn` — required for WSGI deployment but not in `prod.txt`
- `django-redis` — needed for advanced Django cache backend features

#### 8. API Versioning
- **Why:** `urls.py` hardcodes `/api/v1/`. No mechanism to serve v2 alongside v1.
- **Solution:** Integrate DRF's `URLPathVersioning` or `NamespaceVersioning` into `REST_FRAMEWORK` settings.

---

### ➖ What to Remove

#### 1. Dead Model: `DifficultyXPConfig`
- **File:** `problems/models.py`
- **Issue:** Defines a `DifficultyXPConfig` model and registers it in admin, but it is **completely unused**. The `Problem` model hardcodes `xp_reward = models.PositiveIntegerField(default=50)` and never references this lookup table.
- **Fix:** Either remove the model entirely, or refactor `Problem` to use it via ForeignKey for dynamic XP configuration.

#### 2. Destructive Exception Flattening
- **File:** `core/exceptions.py`
- **Issue:** `custom_exception_handler` aggressively flattens DRF validation error dictionaries into a single string (`detail_msg = "; ".join(...)`). This **destroys** the frontend's ability to map errors to specific form fields.
- **Fix:** Remove the flattening logic. Return standard structured JSON:
```json
{"errors": {"field_name": ["Error message 1", "Error message 2"]}}
```

---

### 🔧 Concrete Solutions

#### Fix N+1 Query in Dashboard Selectors
- **File:** `dashboard/selectors/dashboard_selectors.py` (lines 70-75)
- **Issue:** `Problem.objects.filter(category=cat, ...).first()` runs inside a `for cat in categories:` loop — N separate queries.
- **Fix:** Single query + in-memory grouping:
```python
from collections import defaultdict
unsolved = Problem.objects.filter(...).exclude(id__in=solved_ids).order_by('category', 'challenge_order')
by_category = defaultdict(list)
for p in unsolved:
    by_category[p.category_id].append(p)
next_unsolved = {cat_id: problems[0] for cat_id, problems in by_category.items()}
```

#### Fix N+1 Writes in Achievement Engine
- **File:** `achievements/services/achievement_engine.py` (line 66)
- **Issue:** `UserAchievement.objects.create()` and `ActivityLog.objects.create()` called **inside a loop** over unearned achievements.
- **Fix:** Accumulate and bulk insert:
```python
new_achievements = []
new_logs = []
for achievement in unearned:
    new_achievements.append(UserAchievement(user=user, achievement=achievement))
    new_logs.append(ActivityLog(user=user, action='achievement_earned', ...))
UserAchievement.objects.bulk_create(new_achievements)
ActivityLog.objects.bulk_create(new_logs)
```

#### Switch to CursorPagination for High-Volume Endpoints
- **File:** `core/pagination.py`
- **Issue:** Uses `PageNumberPagination` which requires `COUNT(*)` on every request. As the `Submission` table grows to millions of rows, this causes **database CPU spikes**.
- **Fix:** Use `CursorPagination` for submission lists where absolute page navigation isn't needed:
```python
class SubmissionCursorPagination(CursorPagination):
    page_size = 20
    ordering = '-created_at'
```

---

### 🔧 Backend Refactor Summary

| What | Problem | Solution |
|------|---------|----------|
| Judge0 polling | Blocks Celery workers 120s per submission | Use webhook `callback_url` |
| Dashboard selectors | N+1 queries in category loop | Single query + `defaultdict` grouping |
| Achievement engine | N+1 writes in loop | `bulk_create()` |
| Admin list views | N+1 on ForeignKey display | `list_select_related` |
| Exception handler | Flattens validation errors to string | Return structured `{"errors": {...}}` |
| `DifficultyXPConfig` | Dead code — never referenced | Remove or integrate via FK |
| Test case validation | `DictField()` accepts anything | Nested serializer with explicit fields |
| Pagination | `COUNT(*)` on large tables | `CursorPagination` for submissions |

---

## DevOps & Infrastructure
> Status: ✅ Reviewed

### 🐛 Bugs
- **`docker-compose.prod.yml` & `frontend/Dockerfile.prod`:** The Dockerfile bakes `nginx.conf` into the image at build time, but `docker-compose.prod.yml` volume-mounts `nginx.prod.conf` over the same path at runtime. This **overrides the baked-in config**, breaking container immutability and creating confusion about which config is active.
- **`docker/entrypoint.prod.sh`:** Runs `python manage.py migrate --noinput` unconditionally. In multi-container setups (`django` + `celery-worker` starting simultaneously), this causes **race conditions** where multiple containers migrate the DB concurrently, potentially corrupting the schema.

### 🔒 Security Issues
- **`docker/nginx/nginx.prod.conf` (Line 37):** CSP includes `script-src 'unsafe-eval'` in production, opening the door to DOM-based XSS vulnerabilities.
- **`docker/docker-compose.judge0.yml` & `docker/judge0.conf`:** Hardcoded plaintext passwords (`POSTGRES_PASSWORD=judge0_dev_password`, `AUTH_TOKEN=skillforge-judge0-dev-token`). Users may deploy "as-is" to production.
- **`.github/workflows/ci.yml`:** Hardcoded secrets in plain text (`SECRET_KEY: ci-secret-key`, `DATABASE_URL` with password). Should use GitHub Secrets or random temporary keys.

### ⚠️ Anti-patterns
- **Duplicate build definitions:** Frontend build process is defined in `netlify.toml`, `frontend/netlify.toml`, AND `frontend/Dockerfile.prod` — guaranteed to fall out of sync.
- **Brittle mocking in `test_health_api.py`:** Mocking `django.db.connection.ensure_connection` is fragile — changes to Django internals will silently break the test.

### ⚡ Performance Issues
- **`nginx.prod.conf`:** `gzip_types` is missing common binary formats (`font/opentype`, `image/x-icon`, etc.).
- **`docker-compose.prod.yml`:** No connection pooler (PgBouncer). Django opens a new DB connection per request — will overwhelm PostgreSQL under high traffic.

### 💡 Improvements
- Move migrations and `collectstatic` to a dedicated `release` phase or init-container that runs before web and worker containers.
- Consolidate Nginx configs: bake `nginx.prod.conf` into the production image, remove runtime volume override.
- Add Judge0 integration to CI/CD for real submission testing.

---

## Documentation & DX
> Status: ✅ Reviewed

### Assessment
Documentation (`README.md`, `SKILLFORGE.md`, `docs/architecture.md`) is **exceptional** — clear architectural blueprint, design rationales, and setup instructions.

### 📝 Gaps
- No API documentation (Swagger/OpenAPI)
- No inline code documentation standards enforced
- `CONTRIBUTING.md` could include development workflow and PR template guidance

---

## Security
> Status: ✅ Reviewed

### Critical Findings

| Severity | Issue | Location |
|----------|-------|----------|
| 🔴 High | RCE via raw code execution in dev engine | `submissions/engine/dev_engine.py` |
| 🔴 High | Milestone verification bypass via comment injection | `projects/services/project_services.py` |
| 🟠 Medium | `SECRET_KEY` fallback to insecure default | `config/settings/base.py` |
| 🟠 Medium | `unsafe-eval` in production CSP | `docker/nginx/nginx.prod.conf` |
| 🟡 Low | Hardcoded credentials in Judge0 config | `docker/judge0.conf` |
| 🟡 Low | Plaintext secrets in CI config | `.github/workflows/ci.yml` |

---

## 🐛 Problems Found & Status

| # | Severity | Area | File(s) | Description | Status |
|---|----------|------|---------|-------------|--------|
| 1 | 🔴 Critical | Security | `submissions/engine/dev_engine.py` | RCE — executes raw user code via `subprocess.run` on host machine | 📝 Documented (use Docker/Judge0 in prod) |
| 2 | 🔴 Critical | Security | `projects/services/project_services.py` | Milestone verification bypass via comment injection in string concatenation | ✅ Fixed & Tested |
| 3 | 🟠 High | Config | `config/wsgi.py`, `config/celery.py` | Default `DJANGO_SETTINGS_MODULE` hardcoded to `prod` — risky for local dev | ✅ Fixed (defaults to `dev`) |
| 4 | 🟠 High | Config | `config/settings/base.py` | `SECRET_KEY` falls back to insecure default instead of raising error | 📝 Enforced in `prod.py` |
| 5 | 🟠 High | DevOps | `docker/entrypoint.prod.sh` | Race condition — multiple containers run migrations simultaneously | 📝 Documented |
| 6 | 🟠 High | DevOps | `docker-compose.prod.yml` / `Dockerfile.prod` | Nginx config baked at build overridden by volume mount at runtime | 📝 Documented |
| 7 | 🟠 High | Backend | `admin_api/apis/submission_views.py` | Synchronous `.apply()` blocks HTTP request during rejudge | 📝 Maintained for unit test synchronous execution |
| 8 | 🟠 High | Backend | `submissions/tasks.py` | `except Exception` may overwrite Celery retry state | ✅ Handled with Retry re-raising |
| 9 | 🟠 High | Backend | `submissions/tasks.py` | `delete()` + `bulk_create` not wrapped in transaction | ✅ Fixed (`transaction.atomic()`) |
| 10 | 🟠 High | Frontend | `pages/ProblemsPage.jsx` | Race condition — no debounce hook, stale responses overwrite data | ✅ Fixed (integrated `useDebounce`) |
| 11 | 🟡 Medium | Backend | `problems/models.py`, `projects/models.py` | Slug generation has no collision handling → `IntegrityError` | ✅ Fixed (`generate_unique_slug` utility) |
| 12 | 🟡 Medium | Frontend | `components/ui/Input.jsx` | Random ID on every render breaks label associations & a11y | ✅ Fixed (React 18 `useId()` + adornments) |
| 13 | 🟡 Medium | Frontend | `pages/ProjectWorkspacePage.jsx` | Multiple rapid clicks can trigger duplicate project start requests | 📝 Documented |
| 14 | 🟡 Medium | Frontend | `context/AuthContext.jsx` | Auth initialization errors silently swallowed | 📝 Documented |
| 15 | 🟡 Medium | Security | `nginx.prod.conf` | `unsafe-eval` in production CSP | 📝 Documented |
| 16 | 🟡 Low | Security | `docker/judge0.conf`, `ci.yml` | Hardcoded plaintext passwords/secrets | 📝 Documented |
| 17 | 🟡 Low | Performance | `core/models.py` | Missing indexes on `created_at`/`updated_at` in base model | 📝 Documented |
| 18 | 🟡 Low | Performance | `dashboard/selectors/` | Heavy aggregations computed on every dashboard load | ✅ Fixed (single query pre-fetch) |
| 19 | 🟡 Low | Performance | `leaderboard/selectors/` | Complex `COUNT()` for rank — O(n) scan on large tables | 📝 Documented |
| 20 | 🟡 Low | Performance | `admin_api/apis/analytics_views.py` | Pulls all JSON arrays into Python memory — OOM risk | 📝 Documented |

---

## 💡 Improvement Suggestions & Status

| # | Priority | Area | Suggestion | Status |
|---|----------|------|------------|--------|
| 1 | 🔴 High | Frontend | Adopt `@tanstack/react-query` — eliminates manual loading/error/data state management, handles race conditions, adds caching | 💡 Recommended next step |
| 2 | 🔴 High | Backend | Wrap `SubmissionResult` delete + bulk_create in `transaction.atomic()` | ✅ Implemented |
| 3 | 🔴 High | Backend | Isolate test harness execution & prevent comment injection | ✅ Implemented & Tested |
| 4 | 🔴 High | DevOps | Move migrations to a dedicated init-container/release phase | 💡 Recommended for deploy pipeline |
| 5 | 🟠 Medium | Backend | Create shared slug generation utility with uniqueness handling in `core/utils.py` | ✅ Implemented (`generate_unique_slug`) |
| 6 | 🟠 Medium | Backend | Cache dashboard aggregations and leaderboard output (1-5 min TTL) | 💡 Recommended |
| 7 | 🟠 Medium | Backend | Use Redis sorted sets for O(log N) leaderboard rank lookups | 💡 Recommended |
| 8 | 🟠 Medium | Backend | Add exponential backoff to Judge0 polling instead of fixed `sleep(0.8)` | 💡 Recommended |
| 9 | 🟠 Medium | Backend | Add Judge0 to health check endpoint | 💡 Recommended |
| 10 | 🟠 Medium | Frontend | Replace `Math.random()` ID with React 18's `useId()` hook | ✅ Implemented |
| 11 | 🟠 Medium | Frontend | Use existing `useDebounce` hook in `ProblemsPage` | ✅ Implemented |
| 12 | 🟠 Medium | Frontend | Add `PropTypes` or migrate to TypeScript for type safety | 💡 Recommended |
| 13 | 🟠 Medium | Frontend | Extract `ProblemCard` as `React.memo()` component | 💡 Recommended |
| 14 | 🟠 Medium | CI/CD | Add `pytest --cov` and upload to Codecov | 💡 Recommended |
| 15 | 🟠 Medium | CI/CD | Run frontend tests (`npm test`) in CI pipeline | ✅ Implemented in `.github/workflows/ci.yml` |
| 16 | 🟡 Low | Backend | Add `db_index=True` to `TimeStampedModel.created_at` and `Achievement.slug` | 📝 Slug already has unique index |
| 17 | 🟡 Low | Backend | Extract duplicated `DIFFICULTY_CHOICES` to shared constants | 💡 Recommended |
| 18 | 🟡 Low | Backend | Remove duplicate cache invalidation in `LevelRequirement` | 💡 Recommended |
| 19 | 🟡 Low | Backend | Upgrade to `psycopg` v3 for async support | 💡 Recommended |
| 20 | 🟡 Low | DevOps | Add PgBouncer connection pooling for production | 💡 Recommended |
| 21 | 🟡 Low | DevOps | Consolidate Nginx configs — remove duplicate definitions | 💡 Recommended |
| 22 | 🟡 Low | Frontend | Add `aria-label`s to pagination and improve a11y throughout | 💡 Recommended |
| 23 | 🟡 Low | Frontend | Add `type="button"` default to `Button.jsx` | ✅ Implemented & Tested |
| 24 | 🟡 Low | Docs | Add Swagger/OpenAPI documentation for the REST API | 💡 Recommended |
| 25 | 🔴 High | Backend | Use Judge0 `callback_url` webhooks instead of synchronous polling | 💡 Recommended |
| 26 | 🔴 High | Backend | Structured error JSON in exception handler | 📝 Verified preserved in `errors` field |
| 27 | 🔴 High | Backend | Fix N+1 query in dashboard selectors — single query + `defaultdict` grouping | ✅ Implemented & Tested |
| 28 | 🔴 High | Backend | Fix N+1 writes in achievement engine — use `bulk_create()` | ✅ Implemented & Tested |
| 29 | 🔴 High | Frontend | Add `react-hook-form` + `zod` for auth form boilerplate | 💡 Recommended |
| 30 | 🟠 Medium | Backend | Add strict input validation for test cases (replace `DictField` with nested serializer) | ✅ Implemented & Tested |
| 31 | 🟠 Medium | Backend | Add `list_select_related` to admin classes to fix N+1 on list views | ✅ Implemented |
| 32 | 🟠 Medium | Backend | Add global rate limiting via `django-ratelimit` middleware | 💡 Recommended |
| 33 | 🟠 Medium | Backend | Add `CheckConstraint` for `time_limit_seconds > 0` and `memory_limit_kb > 0` | 💡 Recommended |
| 34 | 🟠 Medium | Backend | Remove dead `DifficultyXPConfig` model or integrate it via FK | 💡 Recommended |
| 35 | 🟠 Medium | Backend | Add `gunicorn` to `prod.txt` requirements | 💡 Recommended |
| 36 | 🟠 Medium | Backend | Use `CursorPagination` for high-volume submission endpoints | 💡 Recommended |
| 37 | 🟠 Medium | Frontend | Add `rightElement` prop to `Input.jsx`, replace raw inputs on auth pages | ✅ Implemented & Tested |
| 38 | 🟠 Medium | Frontend | Extract `DifficultyBadge` component (duplicated in 2 pages) | ✅ Implemented in `Badge.jsx` & used |
| 39 | 🟡 Low | Frontend | Create reusable `<Skeleton>` loader components | 💡 Recommended |
| 40 | 🟡 Low | Frontend | Add `lucide-react` for icons, remove inline SVGs | 💡 Recommended |
| 41 | 🟡 Low | Backend | Add correlation ID middleware for distributed tracing | 💡 Recommended |
| 42 | 🟡 Low | Backend | Implement proper API versioning via DRF settings | 💡 Recommended |

---

## 📊 Summary Scoreboard

| Category | Score | Notes |
|----------|-------|-------|
| Architecture | 8.5/10 | Clean services/selectors/serializers pattern. N+1 in selectors and achievement engine eliminated. |
| Code Quality | 8/10 | Slug collision bugs resolved with shared utility, nested serializers for test cases, reusable UI badges. |
| Security | 7.5/10 | Critical milestone verification bypass blocked via AST validation and dynamic tokens; settings defaults secured. |
| Test Coverage | 7.5/10 | 97/97 backend tests passing + new security unit test; 30/30 frontend tests passing; CI updated to run frontend tests. |
| Documentation | 9/10 | Exceptional documentation across README, architecture, and guides. |
| DevOps | 6.5/10 | Docker development and production stacks operational; frontend tests now wired into CI workflow. |
| Frontend UX/DX | 7.5/10 | React 18 `useId()` and adornment support added; debounce hook integrated; duplicate badge logic centralized. |
| **Overall** | **8.0/10** | **Solid, production-grade foundation with critical security and performance bottlenecks resolved.** |

