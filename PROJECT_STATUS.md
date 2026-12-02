# Project Status

**Last audited:** 2026-12-02

## Project Overview

- **Repository:** [Atrasoufi/ecommerce-drf-api](https://github.com/Atrasoufi/ecommerce-drf-api)
- **Purpose:** A scalable e-commerce backend built with Django REST Framework.
- **Primary capabilities:** JWT authentication, product catalog, shopping cart, orders, payments, reviews, wishlist, blog, FAQ/contact support, and API documentation.
- **Technology stack:**
  - Python
  - Django 6.1.2
  - Django REST Framework 3.18.3
  - SimpleJWT 5.5.1
  - django-environ
  - django-filter
  - django-cors-headers
  - drf-spectacular
  - Pillow
  - PostgreSQL-oriented environment configuration
- **Architecture:** Django apps under `apps/`, shared project configuration under `config/`, documentation under `docs/`, and Django REST endpoints organized by application models, serializers, views, and URLs. Shared infrastructure includes base models, permissions, pagination, and service-layer patterns.

## Current Development Status

Development is active and the project has a substantial backend foundation. The remote default branch is `develop`.

The repository most recently merged Debug Toolbar support. A significant architecture and configuration cleanup was merged shortly before that. The project also has a large backlog of open release, QA, security, API, and test issues.

**Verified facts:**
- Remote branch structure and issue/PR state were retrieved from GitHub.
- The latest commit on `develop` added Django Debug Toolbar support.
- There is an open PR #109 titled `fix code`.
- There are 25 open issues covering unfinished implementation and release work.

**Not verified:**
- Local Git branch and working-tree status
- Local/remote branch divergence
- Whether tests pass in the current local environment
- Whether every implemented endpoint works at runtime
- Whether all migrations apply cleanly in a fresh database

## Completed Features

The following are supported by merged code/history or repository documentation:

- Django project structure and environment-separated settings
- JWT login, refresh, and logout
- Shared custom user/authentication foundations
- Product and category foundations
- Shopping cart foundations
- Review model/API foundations
- Blog post and comment management
- FAQ serializer/API work
- Shared base models, permissions, pagination, and service-layer patterns
- Standardized serializers, URLs, and API test conventions
- Hardened environment, CORS, and email configuration
- Django Debug Toolbar integration for development
- API documentation configuration with `drf-spectacular`

These items represent implemented code evidence, not a guarantee that all paths are fully tested or production-ready.

## Incomplete Features

Open issues indicate the following remaining work:

- Final product API hardening: filtering, permissions, and tests
- Complete cart API edge cases and tests
- Order and OrderItem models
- Create, list, retrieve, and cancel order APIs
- Basic payment flow
- Wishlist review and completion work
- Comment API completion
- Contact Us API
- FAQ models/API completion and validation
- Authentication/user-model hardening
- Naming and broken-module cleanup
- Environment-variable and settings standardization
- CI/CD pipeline setup
- Production configuration hardening
- API documentation and endpoint smoke tests
- Comprehensive auth, product, cart, and order tests
- Final QA and bug fixes
- Final release review and merge preparation

An open PR, [#109 `fix code`](https://github.com/Atrasoufi/ecommerce-drf-api/pull/109), must be reviewed before unrelated implementation work proceeds.

## Git and Development Position

- **Current remote default/development branch:** `develop`
- **Main branch:** `main`, protected
- **Last meaningful commit:** `6a8a42f` — merge of PR #108, `feat: add Django Debug Toolbar for development debugging`
- **Meaningful commit date:** 2026-11-28
- **Immediately preceding work:** Architecture/configuration cleanup, shared permissions and base models, service/serializer/URL/test standardization, and critical configuration hardening
- **Other remote branches:**
  - `Fix-critical-config-and-repo-cleanup`
  - `fix-critical-confing-and-repo` (contains a likely spelling inconsistency)

The exact local branch, uncommitted changes, and local/remote divergence could not be verified from remote GitHub metadata.

## Known Bugs and Technical Debt

- Open PR #109 is merged only as a candidate change; it is not verified as complete.
- Test coverage and runtime behavior are not proven in this document.
- 25 open issues explicitly include QA, authentication, cart, product, order, payments, support API, and release concerns.
- Production database, migrations, and deployment configuration require verification.
- Django 6.1.2 and several pinned dependencies are unusually recent/future-dated relative to older environments; compatibility must be tested locally.
- The repository contains a misspelled feature branch name.
- No verified CI success/failure status was established during this audit.
- Potential external-service and secret configuration issues cannot be assessed without the local environment and test execution.

## Exact Next Development Task

**Review and validate open PR #109 (`fix code`) before starting other implementation work.**

The PR title does not define a scope or implementation area. Do not merge or rewrite it based on assumptions.

Required steps:

1. Inspect the PR diff and changed files.
2. Determine whether it affects configuration, models, migrations, API logic, or tests.
3. Confirm that no secrets or generated local artifacts are included.
4. Check migration changes with `python manage.py makemigrations --check --dry-run`.
5. Run the test suite and relevant endpoint smoke tests.
6. Address review findings or close it only after a verified resolution.

## Prioritized Roadmap

1. **Immediate: review PR #109**
   - Necessary because it is the latest remote work and may represent the exact stopping point.
   - Relevant modules: all files changed by the PR.

2. **Run and complete test coverage**
   - Address issue #82 and run auth, product, cart, and order flow tests.
   - Relevant areas: `apps/*/tests/`, `manage.py`, and DRF settings.

3. **Harden core commerce flows**
   - Complete issue #75–#81 for authentication, products, cart, orders, and payments.
   - Relevant areas: authentication, product, cart, order, and payment Django apps.

4. **Finish support and content APIs**
   - Complete blog/comment, FAQ, and contact issues.
   - Relevant areas: blog, FAQ, and contact models, serializers, views, URLs, and migrations.

5. **Complete API documentation and smoke testing**
   - Address issue #83 and verify endpoints against a fresh database.
   - Relevant areas: `config/urls.py`, `drf-spectacular` settings, and API schema output.

6. **Production and CI/CD hardening**
   - Address issues #91–#93.
   - Relevant areas: `.github/workflows/`, environment settings, secrets, database configuration, migrations, Docker/deployment files, and release processes.

7. **Final QA and release**
   - Complete issue #90 and final release review.
   - Relevant areas: all apps, test suite, schema, documentation, and deployment configuration.

## Important Commands

Run commands from the repository root.

### Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
```

On Windows PowerShell, activate the virtual environment with:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Development Server

```bash
python manage.py runserver
```

The Django Debug Toolbar is intended for development; confirm its settings use a development-only environment.

### Tests

```bash
python manage.py test
```

For verbose output:

```bash
python manage.py test --verbosity=2
```

For a single app, replace `<app_name>`:

```bash
python manage.py test apps.<app_name>
```

### Django/System Checks

```bash
python manage.py check
python manage.py makemigrations --check --dry-run
python manage.py showmigrations
```

### Schema and Documentation

```bash
python manage.py spectacular --file docs/openapi.yaml
```

Use the actual schema file or command options documented by the repository if `docs/openapi.yaml` differs.

### Git Position and Updates

```bash
git status --short --branch
git branch --all
git log -10 --oneline --decorate
git fetch --all --prune
git log --oneline --decorate --left-right HEAD...origin/develop
git diff --stat origin/develop
```

## Maintenance Rule

Update this file whenever a meaningful development milestone is completed, including merged features, resolved blockers, test-suite improvements, release work, architecture changes, or confirmed bug fixes. Preserve verified facts separately from assumptions and do not mark a feature complete solely because code exists.
