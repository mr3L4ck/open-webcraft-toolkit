#!/usr/bin/env python3
"""QA Tool Router: discovery -> selection -> approval -> execution planning -> evidence.

Layer separation (strict, no cross-layer writes):
  1. discover_project()   - read-only project + tool detection. No external process
     launch, no installs, no downloads, no server launches, no execution of
     project code.
  2. select_tools()       - conditional selection against the static registry and
     task requirements. Produces per-tool status records; never executes.
  3. apply_approvals()    - owner approval + bounded execution controls (k6).
  4. plan_execution()     - command plans for approved tools only. Plans are
     strings; this module never runs them.
  5. record_results() / generate_report() - evidence collection and reporting.
     Reports redact secret-shaped values and are written only to the out dir.

Status vocabulary (never conflated):
  supported/documented, detected, installed, compatible, selected,
  owner-approved, executed -> passed/failed/blocked/not-run.
A tool documented in the registry is supported, not executed. A selected tool
is not executed until approval and an owner runs the planned command and a
result is recorded.
"""

import argparse
import json
import os
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

# --- Static, data-only knowledge (mirrors references/TOOL-REGISTRY.json) ---

EXCLUDED_DIRS = {
    "node_modules", "dist", "build", "out", "release", "coverage",
    "vendor", ".venv", "venv", "env", ".env", "target", "obj", "bin",
    ".gradle", ".cache", "__pycache__", ".git", ".next", ".nuxt",
    ".pytest_cache", ".mypy_cache",
}

MANIFEST_LANGUAGE = {
    "package.json": ("javascript",),
    "tsconfig.json": ("typescript",),
    "requirements.txt": ("python",),
    "setup.py": ("python",),
    "pyproject.toml": ("python",),
    "Pipfile": ("python",),
    "composer.json": ("php",),
    "pom.xml": ("java",),
    "build.gradle": ("java",),
    "build.gradle.kts": ("java",),
    "settings.gradle": ("java",),
    "go.mod": ("go",),
    "go.work": ("go",),
    "Cargo.toml": ("rust",),
    "Gemfile": ("ruby",),
    "*.csproj": ("csharp",),
    "*.sln": ("csharp",),
    "CMakeLists.txt": ("cpp",),
}

PACKAGE_MANAGER_BY_LOCKFILE = {
    "package-lock.json": "npm",
    "pnpm-lock.yaml": "pnpm",
    "yarn.lock": "yarn",
    "bun.lockb": "bun",
    "bun.lock": "bun",
    "poetry.lock": "poetry",
    "Pipfile.lock": "pipenv",
    "uv.lock": "uv",
    "composer.lock": "composer",
    "Cargo.lock": "cargo",
    "go.sum": "go modules",
    "gradle.lockfile": "gradle",
}

LOCKFILE_LANGUAGE = {
    "package-lock.json": "javascript", "pnpm-lock.yaml": "javascript",
    "yarn.lock": "javascript", "bun.lockb": "javascript", "bun.lock": "javascript",
    "poetry.lock": "python", "Pipfile.lock": "python", "uv.lock": "python",
    "composer.lock": "php", "Cargo.lock": "rust", "go.sum": "go",
}

FRAMEWORK_MARKERS = {
    "react": "react", "vue": "vue", "@angular/core": "angular",
    "svelte": "svelte", "next": "next", "nuxt": "nuxt",
    "express": "express", "fastapi": "fastapi", "django": "django",
    "flask": "flask", "rails": "ruby-on-rails", "laravel": "laravel",
}

CI_CONFIGS = [
    ".github/workflows", ".gitlab-ci.yml", "Jenkinsfile",
    "azure-pipelines.yml", ".circleci/config.yml",
]

API_SCHEMA_CANDIDATES = [
    "openapi.json", "openapi.yaml", "openapi.yml",
    "swagger.json", "swagger.yaml", "schema.graphql", "graphql/schema.graphql",
]

BROWSERS = ("chromium", "firefox", "webkit")


def _now_iso():
    return datetime.now(timezone.utc).isoformat()


# ---------------------------------------------------------------------------
# Registry
# ---------------------------------------------------------------------------

REQUIRED_TOOLS = (
    "playwright", "cypress", "axe_core", "schemathesis",
    "stryker", "lighthouse", "k6",
)


def load_registry(path):
    """Load and validate the static tool registry.

    Rejects runtime-state fields so the registry stays static data.
    Raises ValueError with a precise message on malformed input.
    """
    p = Path(path)
    if not p.is_file():
        raise ValueError("registry not found: {}".format(path))
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError("registry is not valid JSON: {}".format(exc))
    if not isinstance(data, dict) or "tools" not in data:
        raise ValueError("registry must be an object with a 'tools' key")
    tools = data["tools"]
    if not isinstance(tools, dict):
        raise ValueError("registry 'tools' must be an object")
    missing = [t for t in REQUIRED_TOOLS if t not in tools]
    if missing:
        raise ValueError("registry missing required tools: {}".format(", ".join(missing)))
    for name, entry in tools.items():
        if not isinstance(entry, dict):
            raise ValueError("registry tool '{}' must be an object".format(name))
        for field in ("description", "prerequisites", "executables", "package_markers"):
            if field not in entry:
                raise ValueError("registry tool '{}' lacks field '{}'".format(name, field))
        for forbidden in ("runtime_status", "installed_now", "executed"):
            if forbidden in entry:
                raise ValueError(
                    "registry tool '{}' contains runtime-state field '{}'; "
                    "runtime state belongs in generated reports only".format(name, forbidden)
                )
    return data


# ---------------------------------------------------------------------------
# Layer 1: discovery (strictly read-only)
# ---------------------------------------------------------------------------

def _safe_read_json(path, limit_bytes=256 * 1024):
    """Read + JSON-parse a manifest. Returns (data, error|None). Never raises."""
    try:
        raw = path.read_bytes()[:limit_bytes]
        return json.loads(raw.decode("utf-8", errors="replace")), None
    except (OSError, json.JSONDecodeError, UnicodeDecodeError) as exc:
        return None, type(exc).__name__
    except Exception as exc:  # pragma: no cover - defensive
        return None, type(exc).__name__


def _local_bin_candidates(app_dir):
    cands = []
    if (app_dir / "node_modules").is_dir():
        cands.append(app_dir / "node_modules" / ".bin")
    if (app_dir / ".venv").is_dir():
        cands.append(app_dir / ".venv" / "bin")
        cands.append(app_dir / ".venv" / "Scripts")
    if (app_dir / "venv").is_dir():
        cands.append(app_dir / "venv" / "bin")
        cands.append(app_dir / "venv" / "Scripts")
    if (app_dir / "vendor" / "bin").is_dir():
        cands.append(app_dir / "vendor" / "bin")
    if (app_dir / "tools").is_dir():
        cands.append(app_dir / "tools")
    return cands


def _playwright_cache_dirs():
    """Cross-platform Playwright browser cache locations (read-only check)."""
    dirs = []
    home = Path.home()
    if os.name == "nt":
        local = os.environ.get("LOCALAPPDATA")
        if local:
            dirs.append(Path(local) / "ms-playwright")
        if (home / ".cache" / "ms-playwright").exists():
            dirs.append(home / ".cache" / "ms-playwright")
    else:
        xdg = os.environ.get("XDG_CACHE_HOME")
        if xdg:
            dirs.append(Path(xdg) / "ms-playwright")
        if home.name:
            dirs.append(home / ".cache" / "ms-playwright")
            mac = home / "Library" / "Caches" / "ms-playwright"
            if sys.platform == "darwin":
                dirs.append(mac)
    return [d for d in dirs if d.is_dir()]


def _find_tool_executable(name, local_dirs):
    """Return where a tool is available (global PATH or project-local dirs), or None.

    File-existence checks only; nothing is launched. On Windows, npm shims may
    be .exe or .cmd, so all variants are probed.
    """
    on_path = shutil.which(name)
    if on_path:
        return "global:{}".format(on_path)
    variants = [name] if os.name != "nt" else [name, name + ".exe", name + ".cmd"]
    for d in local_dirs:
        if not d or not d.is_dir():
            continue
        for v in variants:
            hit = d / v
            if hit.is_file() and os.access(str(hit), os.X_OK | os.R_OK):
                return "local:{}".format(hit)
    return None


def discover_app(app_dir, registry):
    """Discover one application directory. Read-only; never executes anything."""
    app_dir = Path(app_dir)
    ctx = {
        "path": str(app_dir),
        "language": None,
        "languages": [],
        "framework": None,
        "package_manager": None,
        "manifests": [],
        "manifest_errors": {},
        "lockfiles": [],
        "ci_configs": [],
        "test_runner_configs": [],
        "browser_frameworks": [],
        "api_schemas": [],
        "existing_runners": {},
        "local_tools": {},
        "read_only": True,
    }

    if not app_dir.is_dir():
        ctx["error"] = "directory does not exist: {}".format(app_dir)
        return ctx

    # Manifests and language detection.
    found_manifests = []
    for entry in sorted(os.listdir(app_dir)):
        if entry in EXCLUDED_DIRS:
            continue
        p = app_dir / entry
        if not p.is_file():
            continue
        for pat, langs in MANIFEST_LANGUAGE.items():
            if pat.startswith("*") and entry.endswith(pat[1:]):
                found_manifests.append((p, list(langs)))
            elif entry == pat:
                found_manifests.append((p, list(langs)))
    for p, langs in found_manifests:
        ctx["manifests"].append(p.name)
        for lang in langs:
            if lang not in ctx["languages"]:
                ctx["languages"].append(lang)

    # TypeScript refinement for node projects.
    pkg_path = app_dir / "package.json"
    pkg, pkg_err = _safe_read_json(pkg_path)
    if pkg_err:
        ctx["manifest_errors"]["package.json"] = pkg_err
    if isinstance(pkg, dict):
        deps = {}
        for key in ("dependencies", "devDependencies", "peerDependencies"):
            v = pkg.get(key)
            if isinstance(v, dict):
                deps.update(v)
        if "typescript" in deps or (app_dir / "tsconfig.json").is_file():
            if "typescript" not in ctx["languages"]:
                ctx["languages"].insert(0, "typescript")
        ctx["package_json"] = {
            "name": pkg.get("name"),
            "scripts": list((pkg.get("scripts") or {}).keys()),
        }
        for marker, framework in FRAMEWORK_MARKERS.items():
            if marker in deps:
                if framework not in ctx.get("frameworks", []):
                    ctx.setdefault("frameworks", []).append(framework)
        for marker in ("@playwright/test", "playwright"):
            if marker in deps:
                if "playwright" not in ctx["browser_frameworks"]:
                    ctx["browser_frameworks"].append("playwright")
        if "cypress" in deps or (app_dir / "cypress.config.js").exists() \
                or (app_dir / "cypress.config.ts").exists() or (app_dir / "cypress.json").exists():
            if "cypress" not in ctx["browser_frameworks"]:
                ctx["browser_frameworks"].append("cypress")
        if "jest" in deps:
            ctx["test_runner_configs"].append("jest (via package.json deps)")
        if "vitest" in deps:
            ctx["test_runner_configs"].append("vitest (via package.json deps)")

    # Primary language: first detected, preferring app-specific manifest order.
    if ctx["languages"]:
        ctx["language"] = ctx["languages"][0]

    # Lockfiles -> package manager.
    for lock, mgr in PACKAGE_MANAGER_BY_LOCKFILE.items():
        if (app_dir / lock).is_file():
            ctx["lockfiles"].append(lock)
            if mgr and ctx["package_manager"] is None:
                ctx["package_manager"] = mgr
            lang = LOCKFILE_LANGUAGE.get(lock)
            if lang and lang not in ctx["languages"]:
                ctx["languages"].append(lang)
                if ctx["language"] is None:
                    ctx["language"] = lang

    # CI configs.
    wf = app_dir / ".github" / "workflows"
    if wf.is_dir():
        try:
            ctx["ci_configs"].append(".github/workflows ("
                                     + ", ".join(f.name for f in wf.iterdir()
                                                 if f.name.endswith((".yml", ".yaml"))) + ")")
        except OSError:
            ctx["ci_configs"].append(".github/workflows (unreadable)")
    for name in CI_CONFIGS[1:]:
        if (app_dir / name).is_file() or (app_dir / name).is_dir():
            ctx["ci_configs"].append(name)

    # Test runner config files (static name check only).
    for name in ("pytest.ini", "tox.ini", "phpunit.xml", "phpunit.xml.dist",
                 "jest.config.js", "jest.config.ts", "vitest.config.ts",
                 "playwright.config.js", "playwright.config.ts",
                 "cypress.config.js", "cypress.config.ts", "cypress.json"):
        if (app_dir / name).is_file():
            ctx["test_runner_configs"].append(name)

    # API schema candidates.
    for cand in API_SCHEMA_CANDIDATES:
        p = app_dir / cand
        if p.is_file():
            ctx["api_schemas"].append(cand)
    for p in app_dir.glob("*.graphql"):
        if p.is_file():
            ctx["api_schemas"].append(p.name)

    # Executable + package detection: global PATH and project-local bin dirs.
    local_dirs = _local_bin_candidates(app_dir)
    deps = {}
    if pkg_path.is_file():
        d, _ = _safe_read_json(pkg_path)
        if isinstance(d, dict):
            for key in ("dependencies", "devDependencies", "peerDependencies"):
                v = d.get(key)
                if isinstance(v, dict):
                    deps.update(v)
    for tool, entry in registry.get("tools", {}).items():
        exe_names = entry.get("executables") or []
        where = None
        for name in exe_names:
            where = _find_tool_executable(name, local_dirs)
            if where:
                break
        pkg_markers = [m for m in (entry.get("package_markers") or []) if m in deps]
        cfgs = []
        for cf in entry.get("config_files") or []:
            if "*" in cf:
                for hit in app_dir.glob(cf):
                    cfgs.append(hit.name)
            elif (app_dir / cf).is_file():
                cfgs.append(cf)
        detected = bool(where or pkg_markers or cfgs)
        ctx["existing_runners"][tool] = {
            "detected": detected,
            "executable": where,
            "package_markers": pkg_markers,
            "config_files": cfgs,
        }

    # Browser caches (read-only; record names, never launch).
    browser = {}
    for cache in _playwright_cache_dirs():
        for b in BROWSERS:
            for hit in sorted(cache.iterdir()):
                if hit.name.startswith(b) and b not in browser:
                    browser[b] = {"detected": True, "cache": hit.name,
                                 "note": "Playwright browser cache found; version inferred from cache name only"}
    ctx["browser_caches"] = browser
    return ctx


def discover_project(root, registry, max_depth=3, max_apps=50):
    """Discover the root project and any nested applications (monorepo support).

    Walks depth-limited, skipping generated/dependency directories.
    Read-only: no external process launch, no project code execution, no installs.
    """
    root = Path(root)
    result = {
        "root": str(root),
        "read_only": True,
        "discovered_at": _now_iso(),
        "browser_caches": {},
        "apps": [],
        "errors": [],
    }
    if not root.is_dir():
        result["errors"].append("root directory does not exist: {}".format(root))
        result["apps"].append(discover_app(root, registry))
        return result

    def walk(d, depth):
        apps = []
        try:
            entries = sorted(os.listdir(d))
        except OSError as exc:
            result["errors"].append("unreadable directory {}: {}".format(d, exc))
            return apps
        for name in entries:
            if name in EXCLUDED_DIRS:
                continue
            p = d / name
            if not p.is_dir():
                continue
            has_manifest = any((p / m).is_file() for m in ("package.json", "pyproject.toml",
                                                           "requirements.txt", "setup.py",
                                                           "composer.json", "pom.xml",
                                                           "go.mod", "Cargo.toml", "Gemfile",
                                                           "build.gradle"))
            if has_manifest and len(result["apps"]) + len(apps) < max_apps:
                apps.append(p)
            elif depth + 1 <= max_depth:
                apps.extend(walk(p, depth + 1))
        return apps

    # Root app plus nested apps (monorepo support).
    root_ctx = discover_app(root, registry)
    result["apps"].append(root_ctx)
    walked = walk(root, 1)
    for sub in walked:
        result["apps"].append(discover_app(sub, registry))
    result["nested_apps"] = [str(s.relative_to(root)).replace(os.sep, "/") for s in walked]
    result["browser_caches"] = root_ctx.get("browser_caches", {})
    return result


# ---------------------------------------------------------------------------
# Layer 2: selection (no execution, no approval assumed)
# ---------------------------------------------------------------------------

def _new_tool_record(registry, name):
    entry = registry["tools"].get(name, {})
    return {
        "tool": name,
        "supported": True,
        "detected": False,
        "installed": False,
        "compatible": None,
        "selected": False,
        "approval": "pending" if entry.get("requires_owner_approval_to_run") else "not-required",
        "state": "supported",
        "execution": {"executed": False, "result": "not-run"},
        "reasons": [],
        "evidence": {},
    }


def select_tools(task_requirements, context, registry):
    """Conditional tool selection against project context and task requirements.

    Never executes and never assumes approval. Selection records carry the
    full status chain so executed/passed can never be implied by selection.
    """
    tasks = set(task_requirements or ())
    apps = context.get("apps", [])
    root_app = apps[0] if apps else {"browser_frameworks": [], "languages": [], "language": None,
                                     "existing_runners": {}, "manifest_errors": {}}

    records = {name: _new_tool_record(registry, name) for name in REQUIRED_TOOLS}

    def mark(name, state=None, **fields):
        """Set fields on a tool record and compute its planning state.

        State resolution order: an explicit blocked wins, then selected, then
        detected, then not-selected, then supported.
        """
        rec = records[name]
        for k, v in fields.items():
            rec[k] = v
        if state == "blocked":
            rec["state"] = "blocked"
        elif rec.get("selected") or state == "selected":
            rec["state"] = "selected"
        elif rec.get("detected"):
            rec["state"] = "detected"
        elif state == "not-selected":
            rec["state"] = "not-selected"
        else:
            rec["state"] = rec.get("state") or "supported"

    # --- Browser E2E ---
    if "browser_e2e" in tasks:
        detected_runners = list(root_app.get("browser_frameworks", []))
        if "cypress" in detected_runners:
            engine = "cypress"
            mark(engine, detected=True, selected=True, state="selected", compatible=True,
                 reasons=["existing Cypress configuration detected; reuse per decision matrix"],
                 evidence={"browser_frameworks": detected_runners})
            mark("playwright", state="not-selected",
                 reasons=["Cypress already in use; not selected to avoid dual engines"])
        elif "playwright" in detected_runners:
            engine = "playwright"
            mark(engine, detected=True, selected=True, state="selected", compatible=True,
                 reasons=["existing Playwright configuration detected; reuse"],
                 evidence={"browser_frameworks": detected_runners})
            mark("cypress", state="not-selected",
                 reasons=["not selected: project uses Playwright, not Cypress"])
        else:
            engine = "playwright"
            mark(engine, selected=True, state="selected",
                 reasons=["no established browser runner; Playwright preferred default; "
                          "installation and browser download require explicit approval"],
                 evidence={"note": "fresh selection, no detection evidence"})
            mark("cypress", state="not-selected",
                 reasons=["not selected: project does not use Cypress"])
        # axe-core follows the engine when accessibility is requested.
        if "accessibility" in tasks:
            mark("axe_core", selected=True, state="selected", detected=True,
                 reasons=["accessibility requested; axe-core runs inside the selected browser engine"],
                 evidence={"hosts_on": [engine]})

    # --- Accessibility-only must not crash without a browser engine ---
    elif "accessibility" in tasks:
        axe = root_app.get("existing_runners", {}).get("axe_core", {})
        if root_app.get("browser_frameworks"):
            engine = "cypress" if "cypress" in root_app["browser_frameworks"] else "playwright"
            mark(engine, detected=True,
                 reasons=["existing browser engine reused as axe-core host"])
            mark("axe_core", selected=True, state="selected", detected=True,
                 reasons=["accessibility-only: axe-core hosted by detected " + engine],
                 evidence={"hosts_on": [engine]})
        elif axe.get("detected"):
            markers = axe.get("package_markers", [])
            engine = "cypress" if any("cypress" in m for m in markers) else "playwright"
            mark(engine, reasons=["host engine inferred from detected axe-core integration package"])
            mark("axe_core", selected=True, state="selected", detected=True,
                 reasons=["accessibility-only: detected axe-core integration package; "
                          "host engine inferred as " + engine],
                 evidence={"hosts_on": [engine], "markers": markers})
        else:
            mark("axe_core", selected=True, state="blocked",
                 reasons=["accessibility requested but no browser engine detected; "
                          "axe-core needs a host engine (install requires approval)"])
            mark("playwright", state="blocked",
                 reasons=["would host axe-core; installation not approved"])

    # --- API regression: Schemathesis with real schema + target validation ---
    if "api_regression" in tasks:
        schema_evidence = {}
        usable = []
        for app in apps:
            for cand in app.get("api_schemas", []):
                p = Path(app.get("path", ".")) / cand
                ok, note = _validate_schema_file(p, cand)
                schema_evidence[cand] = note
                if ok:
                    usable.append(cand)
        target_env = os.environ.get("SCHEMATHESIS_TARGET") or os.environ.get("API_BASE_URL")
        scripts = []
        for app in apps:
            scripts.extend((app.get("package_json") or {}).get("scripts", []))
        has_target = bool(target_env) or any("schemathesis" in s for s in scripts)
        if usable:
            mark("schemathesis", detected=bool(schema_evidence), state="selected" if has_target else "blocked",
                 selected=has_target,
                 reasons=[("usable schema found: {}; target URL available (env or config)" if has_target
                           else "usable schema found: {}; no target URL source found - "
                          "supply SCHEMATHESIS_TARGET or API_BASE_URL; run stays blocked")
                          .format("; ".join(usable))],
                 evidence={"schemas": schema_evidence, "target_source": has_target})
        else:
            mark("schemathesis", state="blocked",
                 reasons=["no usable OpenAPI/GraphQL schema detected{}; "
                          "Schemathesis requires a valid schema source"
                          .format("; malformed/unvalidated: {}".format(schema_evidence)
                                  if schema_evidence else "")],
                 evidence={"schemas": schema_evidence})

    # --- Mutation: Stryker language compatibility (never Python) ---
    if "mutation" in tasks:
        entry = registry["tools"]["stryker"]
        incompat = set(entry.get("incompatible_languages") or [])
        compat = set(entry.get("compatible_languages") or [])
        langs = set(root_app.get("languages") or ([root_app.get("language")] if root_app.get("language") else []))
        if langs & incompat:
            blocked_langs = sorted(langs & incompat)
            mark("stryker", state="blocked",
                 reasons=["Stryker is incompatible with {} in this project "
                          "(unsupported language/test runner); never selected for Python/pytest"
                          .format(", ".join(blocked_langs))])
        elif langs & compat:
            mark("stryker", selected=True, state="selected",
                 reasons=["Stryker compatible with {} (J/TS, C#, Java, PHP, Ruby); "
                          "bounded mutation scope recommended".format(", ".join(sorted(langs & compat)))],
                 evidence={"languages": sorted(langs & compat)})
        else:
            mark("stryker", state="blocked",
                 reasons=["project language {} not verified compatible with Stryker; "
                          "requires explicit approval and a bounded scope"
                          .format(root_app.get("language") or "unknown")])

    # --- Performance: Lighthouse CI with real config + runnable target ---
    if "performance" in tasks:
        lh_configs = []
        runnable = False
        for app in apps:
            for cf in app.get("existing_runners", {}).get("lighthouse", {}).get("config_files", []):
                lh_configs.append(cf)
                p = Path(app.get("path", ".")) / cf
                data, _ = _safe_read_json(p)
                if isinstance(data, dict) and (data.get("url") or data.get("staticDir")
                                                or data.get("startServer") or data.get("ci")):
                    runnable = True
        if os.environ.get("LIGHTHOUSE_URL"):
            runnable = True
        if lh_configs and runnable:
            mark("lighthouse", detected=True, selected=True, state="selected",
                 reasons=["Lighthouse CI config found with a runnable target"],
                 evidence={"configs": lh_configs})
        elif lh_configs:
            mark("lighthouse", detected=True, state="blocked",
                 reasons=["Lighthouse config found but no runnable target "
                          "(url / staticDir / startServer / LIGHTHOUSE_URL); run stays blocked"],
                 evidence={"configs": lh_configs})
        else:
            mark("lighthouse", state="blocked",
                 reasons=["no Lighthouse CI config detected; a config plus runnable "
                          "target and stable baseline are prerequisites"])

    # --- Load: k6 requires explicit approval + bounded controls ---
    if "load_test" in tasks:
        k6_script = next((p.name for p in
                          [Path(a.get("path", ".")) / n for a in apps for n in ("k6.js", "k6.ts")]
                          if p.is_file()), None)
        if k6_script:
            mark("k6", detected=True, selected=True, state="selected",
                 reasons=["k6 script detected: {}; execution is blocked until the owner "
                          "approves it WITH bounded controls (VUs, duration, target)"
                          .format(k6_script)],
                 evidence={"script": k6_script})
        else:
            mark("k6", state="blocked",
                 reasons=["no k6 script detected; load testing requires a script plus "
                          "bounded authorization (VUs, duration, thresholds)"])
    return records


def _validate_schema_file(path, name):
    """Static usability check for API schema files. No execution, no network."""
    if not path.is_file():
        return False, "file not found"
    try:
        raw = path.read_text(encoding="utf-8", errors="replace")
    except OSError as exc:
        return False, "unreadable: {}".format(exc)
    if not raw.strip():
        return False, "empty file"
    if name.endswith((".json",)):
        try:
            data = json.loads(raw)
        except json.JSONDecodeError as exc:
            return False, "malformed JSON: {}".format(exc)
        if isinstance(data, dict) and ("openapi" in data or "swagger" in data or "paths" in data):
            return True, "valid OpenAPI JSON"
        return False, "JSON without OpenAPI/swagger structure"
    if name.endswith((".yaml", ".yml")):
        # No YAML parser dependency; report honestly.
        return False, "YAML detected but not parse-validated (no YAML dependency); treat as detected-only"
    if name.endswith(".graphql"):
        return True, "GraphQL schema file present (non-empty); target URL still required"
    return False, "unknown schema format"


# ---------------------------------------------------------------------------
# Layer 3: owner approval + bounded execution controls
# ---------------------------------------------------------------------------

def apply_approvals(records, approvals, k6_bounds=None):
    """Apply explicit owner approvals. k6 additionally needs bounds.

    approvals: {tool: note}  k6_bounds: {"vus": int, "duration": str, "target": str}
    """
    for tool, note in (approvals or {}).items():
        if tool not in records:
            continue
        rec = records[tool]
        rec["approval"] = "approved"
        rec["reasons"].append("owner-approved: {}".format(note))
        if tool == "k6":
            b = k6_bounds or {}
            complete = (isinstance(b.get("vus"), int) and b["vus"] > 0
                        and re.fullmatch(r"\d+(s|m|h)", b.get("duration", ""))
                        and bool(b.get("target")))
            rec["evidence"]["k6_bounds"] = {k: b.get(k) for k in ("vus", "duration", "target")}
            if complete:
                rec["state"] = "approved-and-bounded"
                rec["reasons"].append(
                    "bounded execution recorded: {} VUs, {} duration, isolated target "
                    "(values redacted in reports)".format(b["vus"], b["duration"]))
            else:
                rec["state"] = "blocked"
                rec["reasons"].append(
                    "k6 approval incomplete: VUs/duration/target bounds missing or malformed; "
                    "k6 remains blocked (never unbounded)")
        elif rec["state"] == "selected":
            rec["state"] = "approved"
    return records


# ---------------------------------------------------------------------------
# Layer 4: execution planning (strings only; the router never runs commands)
# ---------------------------------------------------------------------------

def plan_execution(records, context):
    """Produce command plans for approved/selected tools. Returned as data."""
    plans = []
    for name, rec in records.items():
        runnable_state = rec["state"] in ("approved", "approved-and-bounded")
        if not runnable_state:
            continue
        if name == "playwright":
            plans.append({"tool": name, "state": rec["state"],
                          "commands": ["npx playwright test"],
                          "note": "requires installed browsers; download needs approval"})
        elif name == "cypress":
            plans.append({"tool": name, "state": rec["state"],
                          "commands": ["npx cypress run"],
                          "note": "requires installed binaries"})
        elif name == "axe_core":
            host = (rec.get("evidence") or {}).get("hosts_on") or ["playwright"]
            plans.append({"tool": name, "state": rec["state"],
                          "commands": ["npx playwright test (axe-core spec)"],
                          "note": "runs inside host engine: {}".format(", ".join(host))})
        elif name == "schemathesis":
            target_var = "SCHEMATHESIS_TARGET" if os.environ.get("SCHEMATHESIS_TARGET") else "API_BASE_URL"
            plans.append({"tool": name, "state": rec["state"],
                         "commands": ["schemathesis run --target ${} <schema>".format(target_var)],
                         "note": "schema-driven; disposable target only; env var referenced by name, value not stored"})
        elif name == "stryker":
            plans.append({"tool": name, "state": rec["state"],
                          "commands": ["npx stryker run --mutate '<bounded scope>'"],
                          "note": "bounded scope required; surviving mutants reported, not hidden"})
        elif name == "lighthouse":
            plans.append({"tool": name, "state": rec["state"],
                          "commands": ["npx lighthouse-ci collect && npx lighthouse-ci assert"],
                          "note": "uses discovered lighthouserc config"})
        elif name == "k6":
            bounds = (rec.get("evidence") or {}).get("k6_bounds", {})
            cmd = "k6 run"
            if bounds.get("vus"):
                cmd += " --vus {}".format(bounds["vus"])
            if bounds.get("duration"):
                cmd += " --duration {}".format(bounds["duration"])
            plans.append({"tool": name, "state": rec["state"],
                         "commands": [cmd],
                         "note": "bounded by owner-approved controls only"})
        else:  # pragma: no cover
            plans.append({"tool": name, "state": rec["state"], "commands": [], "note": "no planner"})
    return plans


# ---------------------------------------------------------------------------
# Layer 5: results + reporting
# ---------------------------------------------------------------------------

_SECRET_PATTERNS = [
    re.compile(r"Bearer\s+[A-Za-z0-9\-._~+/]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
]
_SECRET_KEYS = re.compile(r"(?i)(token|secret|password|passwd|api[_-]?key|credential|target|url|bearer)")


def _redact(obj):
    """Recursively redact secret-shaped strings. Returns a new structure."""
    if isinstance(obj, dict):
        out = {}
        for k, v in obj.items():
            if isinstance(v, str) and _SECRET_KEYS.search(k):
                out[k] = "<REDACTED>"
            else:
                out[k] = _redact(v)
        return out
    if isinstance(obj, list):
        return [_redact(v) for v in obj]
    if isinstance(obj, str):
        for pat in _SECRET_PATTERNS:
            obj = pat.sub("<REDACTED>", obj)
        return obj
    return obj


def record_results(records, results):
    """Record execution evidence. results: {tool: {"exit_code": int, "summary": str}}.

    Only executed tools get passed/failed; all others stay not-run/blocked.
    """
    for tool, res in (results or {}).items():
        if tool not in records:
            continue
        rec = records[tool]
        code = res.get("exit_code")
        rec["execution"] = {
            "executed": True,
            "result": "passed" if code == 0 else "failed",
            "exit_code": code,
        }
        rec["reasons"].append("executed with exit code {}".format(code))
        if res.get("summary"):
            rec["reasons"].append(str(res["summary"])[:400])
    return records


def _markdown_table(records):
    rows = ["| Tool | Supported | Detected | Compatible | Selected | Owner-approved | State | Execution |"]
    rows.append("|---|---|---|---|---|---|---|---|")
    for name in REQUIRED_TOOLS:
        r = records[name]
        rows.append("| {} | {} | {} | {} | {} | {} | {} | {} |".format(
            name,
            "yes" if r["supported"] else "no",
            "yes" if r["detected"] else "no",
            ("yes" if r["compatible"] else "no") if r["compatible"] is not None else "n/a",
            "yes" if r["selected"] else "no",
            r["approval"],
            r["state"],
            r["execution"]["result"],
        ))
    return "\n".join(rows)


def generate_report(context, records, plans, out_dir, registry_path=None):
    """Write JSON + Markdown reports to out_dir. Redacts secrets. One write path."""
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    data = _redact({
        "generated_at": _now_iso(),
        "read_only_discovery": True,
        "project": {
            "root": context.get("root"),
            "apps": [{k: v for k, v in a.items()
                      if k in ("path", "language", "languages", "framework", "package_manager",
                                "manifests", "lockfiles", "ci_configs", "test_runner_configs",
                                "browser_frameworks", "api_schemas", "manifest_errors")}
                     for a in context.get("apps", [])],
            "nested_apps": context.get("nested_apps", []),
            "browser_caches": context.get("browser_caches", {}),
            "errors": context.get("errors", []),
        },
        "tools": records,
        "execution_plans": plans,
        "registry_source": str(registry_path) if registry_path else None,
        "status_semantics": ("selected/owner-approved are planning states, not execution; "
                             "executed/passed/failed only appear after record_results()"),
    })
    json_path = out / "qa-tool-router.json"
    json_path.write_text(json.dumps(data, indent=2, default=str) + "\n", encoding="utf-8")

    md_lines = [
        "# QA Tool Router Report",
        "",
        "Generated: {}".format(data["generated_at"]),
        "Discovery was strictly read-only (no installs, no downloads, no server launches).",
        "",
        "## Project",
        "- Root: `{}`".format(context.get("root")),
        "- Apps: {}".format(", ".join(a.get("path", "?") for a in context.get("apps", [])) or "none"),
        "- Nested: {}".format(", ".join(context.get("nested_apps", [])) or "none"),
        "- Browser caches: {}".format(", ".join(data["project"]["browser_caches"].keys()) or "none detected"),
        "",
        "## Tool Status",
        _markdown_table(records),
        "",
        "## Execution Plans (approved tools only)",
    ]
    if plans:
        for p in plans:
            md_lines.append("- **{}** ({}): `{}` - {}".format(
                p["tool"], p["state"], " ; ".join(p["commands"]), p["note"]))
    else:
        md_lines.append("- none (no tool reached an approved runnable state)")
    md_lines += [
        "",
        "## Notes",
        "- Selection status is never reported as execution status.",
        "- Secret-shaped values were redacted from this report.",
        "- k6 is never unbounded: VUs, duration and target are recorded or the tool stays blocked.",
        "",
    ]
    md_path = out / "qa-tool-router.md"
    md_path.write_text("\n".join(md_lines), encoding="utf-8")
    return str(json_path), str(md_path)


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main(argv=None):
    parser = argparse.ArgumentParser(description="QA Tool Router (read-only discovery + selection planning)")
    parser.add_argument("--root", default=".", help="project root to inspect (default: CWD)")
    parser.add_argument("--registry", default=None, help="path to TOOL-REGISTRY.json")
    parser.add_argument("--task", nargs="+", default=[],
                        help="browser_e2e accessibility api_regression mutation performance load_test")
    parser.add_argument("--discover", action="store_true", help="print discovery context only")
    parser.add_argument("--out-dir", default="results", help="report output directory")
    parser.add_argument("--approve", nargs="+", default=[],
                        help="owner-approved tools, e.g. --approve k6 'bounded local load test'")
    parser.add_argument("--k6-vus", type=int, default=None)
    parser.add_argument("--k6-duration", default=None)
    parser.add_argument("--k6-target", default=None)
    parser.add_argument("--record", action="append", default=[],
                        help="execution evidence: tool=<exit_code> (repeatable)")
    args = parser.parse_args(argv)

    default_registry = (Path(__file__).resolve().parent.parent
                        / "skills" / "automated-qa-testing" / "references" / "TOOL-REGISTRY.json")
    registry_path = Path(args.registry) if args.registry else default_registry
    try:
        registry = load_registry(registry_path)
    except ValueError as exc:
        print("registry error: {}".format(exc), file=sys.stderr)
        return 2

    context = discover_project(args.root, registry)
    if args.discover:
        print(json.dumps(context, indent=2, default=str))
        return 0

    records = select_tools(args.task, context, registry)

    approvals = {}
    parts = list(args.approve)
    if len(parts) % 2:
        parts = parts[:-1]
    for i in range(0, len(parts), 2):
        approvals[parts[i]] = parts[i + 1]
    bounds = {"vus": args.k6_vus, "duration": args.k6_duration, "target": args.k6_target} \
        if "k6" in approvals else None
    apply_approvals(records, approvals, bounds)

    results = {}
    for item in args.record:
        if "=" not in item:
            print("malformed --record '{}': expected tool=exit_code".format(item), file=sys.stderr)
            return 2
        tool, code = item.split("=", 1)
        if tool not in REQUIRED_TOOLS:
            print("unknown tool in --record: {}".format(tool), file=sys.stderr)
            return 2
        try:
            results[tool] = {"exit_code": int(code)}
        except ValueError:
            print("malformed exit code in --record '{}': not an integer".format(item), file=sys.stderr)
            return 2
    record_results(records, results)

    plans = plan_execution(records, context)
    jp, mp = generate_report(context, records, plans, args.out_dir, registry_path)
    print(json.dumps(records, indent=2, default=str))
    print("reports: {} / {}".format(jp, mp))
    return 0


if __name__ == "__main__":
    sys.exit(main())
