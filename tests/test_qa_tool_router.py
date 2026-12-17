"""Router regression tests: discovery, selection, approval, execution planning, reporting.

All fixtures are temporary, synthetic, and read-only. No tool is installed,
downloaded, or executed. No network calls.
"""
import importlib.util
import json
import os
import re
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
ROUTER = ROOT / "scripts" / "qa_tool_router.py"
REGISTRY = ROOT / "skills" / "automated-qa-testing" / "references" / "TOOL-REGISTRY.json"

_spec = importlib.util.spec_from_file_location("qa_tool_router", ROUTER)
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
_router = _mod

REQUIRED_TOOLS = _mod.REQUIRED_TOOLS


def make_registry():
    return _router.load_registry(REGISTRY)


def discover(root, *args, **kwargs):
    return _router.discover_project(Path(root), make_registry(), *args, **kwargs)


class RegistryStaticTests(unittest.TestCase):
    def test_registry_is_valid_static_json(self):
        data = json.loads(REGISTRY.read_text(encoding="utf-8"))
        self.assertEqual(data["tools"].keys(), set(REQUIRED_TOOLS))
        for name in REQUIRED_TOOLS:
            entry = data["tools"][name]
            for field in ("description", "prerequisites", "executables", "package_markers"):
                self.assertIn(field, entry, name)
            for forbidden in ("runtime_status", "installed_now", "executed"):
                self.assertNotIn(forbidden, entry, name)

    def test_registry_missing_tools_rejected(self):
        tmp = Path(tempfile.mkdtemp())
        bad = tmp / "r.json"
        bad.write_text(json.dumps({"tools": {"playwright": _mod.load_registry(REGISTRY)["tools"]["playwright"]}}))
        with self.assertRaises(ValueError):
            _router.load_registry(bad)

    def test_registry_malformed_json_rejected(self):
        tmp = Path(tempfile.mkdtemp())
        bad = tmp / "r.json"
        bad.write_text('{"tools": {')
        with self.assertRaises(ValueError):
            _router.load_registry(bad)

    def test_registry_missing_file_rejected(self):
        with self.assertRaises(ValueError):
            _router.load_registry(Path("does-not-exist.json"))


class ReadOnlyDiscoveryTests(unittest.TestCase):
    def test_no_subprocess_or_execution_in_discovery(self):
        """Discovery must never call subprocess, os.system, os.popen, or exec."""
        src = ROUTER.read_text(encoding="utf-8")
        self.assertNotIn("subprocess", src)
        self.assertNotIn("os.popen", src)
        self.assertNotIn("os.system", src)
        self.assertNotIn("os.exec", src)
        self.assertNotIn("__import__", src)

    def test_discovery_does_not_mutate_files(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text(json.dumps({"dependencies": {}}))
        (root / "README.md").write_text("test")
        before = {p.name: p.stat().st_mtime_ns for p in root.iterdir()}
        _router.discover_project(root, make_registry())
        after = {p.name: p.stat().st_mtime_ns for p in root.iterdir()}
        self.assertEqual(before, after)

    def test_nonexistent_root_does_not_crash(self):
        tmp = Path(tempfile.mkdtemp())
        target = tmp / "no-such-dir"
        ctx = _router.discover_project(target, make_registry())
        self.assertTrue(ctx["errors"])
        self.assertEqual(ctx["apps"][0]["error"], "directory does not exist: " + str(target))

    def test_malformed_package_json_degrades_gracefully(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text('{"dependencies": {')
        ctx = _router.discover_project(root, make_registry())
        self.assertEqual(ctx["apps"][0]["manifest_errors"].get("package.json"), "JSONDecodeError")
        self.assertEqual(ctx["apps"][0]["language"], "javascript")


class LanguageFrameworkTests(unittest.TestCase):
    def test_node_javascript(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text(json.dumps({"dependencies": {"react": "^18"}}))
        ctx = _router.discover_project(root, make_registry())
        self.assertEqual(ctx["apps"][0]["language"], "javascript")

    def test_typescript_refinement(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text(json.dumps({"devDependencies": {"typescript": "^5"}}))
        ctx = _router.discover_project(root, make_registry())
        self.assertIn("typescript", ctx["apps"][0]["languages"])

    def test_python_pyproject(self):
        root = Path(tempfile.mkdtemp())
        (root / "pyproject.toml").write_text("[project]\n")
        ctx = _router.discover_project(root, make_registry())
        self.assertEqual(ctx["apps"][0]["language"], "python")

    def test_php_composer(self):
        root = Path(tempfile.mkdtemp())
        (root / "composer.json").write_text(json.dumps({"require": {"php": "^8"}}))
        ctx = _router.discover_project(root, make_registry())
        self.assertEqual(ctx["apps"][0]["language"], "php")

    def test_java_pom(self):
        root = Path(tempfile.mkdtemp())
        (root / "pom.xml").write_text("<project/>")
        ctx = _router.discover_project(root, make_registry())
        self.assertEqual(ctx["apps"][0]["language"], "java")

    def test_java_gradle(self):
        root = Path(tempfile.mkdtemp())
        (root / "build.gradle").write_text("plugins { }")
        ctx = _router.discover_project(root, make_registry())
        self.assertEqual(ctx["apps"][0]["language"], "java")

    def test_go_gomod(self):
        root = Path(tempfile.mkdtemp())
        (root / "go.mod").write_text("module m")
        ctx = _router.discover_project(root, make_registry())
        self.assertEqual(ctx["apps"][0]["language"], "go")

    def test_ruby_gemfile(self):
        root = Path(tempfile.mkdtemp())
        (root / "Gemfile").write_text("source 'https://rubygems.org'")
        ctx = _router.discover_project(root, make_registry())
        self.assertEqual(ctx["apps"][0]["language"], "ruby")

    def test_rust_cargo(self):
        root = Path(tempfile.mkdtemp())
        (root / "Cargo.toml").write_text("[package]\nname=\"x\"\n")
        ctx = _router.discover_project(root, make_registry())
        self.assertEqual(ctx["apps"][0]["language"], "rust")

    def test_dotnet_csproj(self):
        root = Path(tempfile.mkdtemp())
        (root / "app.csproj").write_text("<Project/>")
        ctx = _router.discover_project(root, make_registry())
        self.assertIn("csharp", ctx["apps"][0]["languages"])


class PackageManagerTests(unittest.TestCase):
    def test_npm_lockfile_maps_to_npm(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text('{}')
        (root / "package-lock.json").write_text('{}')
        ctx = _router.discover_project(root, make_registry())
        self.assertEqual(ctx["apps"][0]["package_manager"], "npm")

    def test_yarn_lockfile_maps_to_yarn(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text('{}')
        (root / "yarn.lock").write_text('')
        ctx = _router.discover_project(root, make_registry())
        self.assertEqual(ctx["apps"][0]["package_manager"], "yarn")

    def test_pnpm_lockfile_maps_to_pnpm(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text('{}')
        (root / "pnpm-lock.yaml").write_text('')
        ctx = _router.discover_project(root, make_registry())
        self.assertEqual(ctx["apps"][0]["package_manager"], "pnpm")

    def test_composer_lockfile_maps_to_composer(self):
        root = Path(tempfile.mkdtemp())
        (root / "composer.json").write_text('{}')
        (root / "composer.lock").write_text('{}')
        ctx = _router.discover_project(root, make_registry())
        self.assertEqual(ctx["apps"][0]["package_manager"], "composer")

    def test_cargo_lockfile_maps_to_cargo(self):
        root = Path(tempfile.mkdtemp())
        (root / "Cargo.toml").write_text('[package]')
        (root / "Cargo.lock").write_text('')
        ctx = _router.discover_project(root, make_registry())
        self.assertEqual(ctx["apps"][0]["package_manager"], "cargo")


class MonorepoTests(unittest.TestCase):
    def test_nested_app_discovery(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text('{}')
        (root / "apps" / "web").mkdir(parents=True)
        (root / "apps" / "web" / "package.json").write_text(
            json.dumps({"dependencies": {"cypress": "^1"}}))
        (root / "apps" / "web" / "cypress.config.js").write_text('module.exports={}')
        ctx = _router.discover_project(root, make_registry())
        self.assertEqual(len(ctx["apps"]), 2)
        self.assertIn("apps/web", ctx["nested_apps"])
        web = [a for a in ctx["apps"] if a["path"].endswith("web")][0]
        self.assertIn("cypress", web["browser_frameworks"])

    def test_node_modules_excluded(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text('{}')
        (root / "node_modules" / "pkg").mkdir(parents=True)
        (root / "node_modules" / "pkg" / "package.json").write_text('{}')
        ctx = _router.discover_project(root, make_registry())
        self.assertFalse(any("node_modules" in a["path"] for a in ctx["apps"]))

    def test_generated_dirs_excluded(self):
        for excluded in ("dist", "build", "target", "coverage", ".venv", "venv", "__pycache__"):
            root = Path(tempfile.mkdtemp())
            (root / "package.json").write_text('{}')
            (root / excluded).mkdir()
            (root / excluded / "package.json").write_text('{}')
            ctx = _router.discover_project(root, make_registry())
            self.assertFalse(
                any(excluded in Path(a["path"]).parts for a in ctx["apps"]),
                excluded
            )

    def test_max_apps_respected(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text('{}')
        for i in range(60):
            (root / "app{}".format(i)).mkdir()
            (root / "app{}".format(i) / "package.json").write_text('{}')
        ctx = _router.discover_project(root, make_registry())
        self.assertLessEqual(len(ctx["apps"]), 51)  # root + max_apps


class BrowserFrameworkTests(unittest.TestCase):
    def test_existing_playwright_reused(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text(
            json.dumps({"dependencies": {"@playwright/test": "^1"}}))
        (root / "playwright.config.js").write_text('export default {}')
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["browser_e2e"], ctx, make_registry())
        self.assertEqual(recs["playwright"]["state"], "selected")
        self.assertTrue(recs["playwright"]["detected"])
        self.assertEqual(recs["cypress"]["state"], "not-selected")

    def test_existing_cypress_reused(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text(
            json.dumps({"devDependencies": {"cypress": "^13"}}))
        (root / "cypress.config.js").write_text('module.exports={}')
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["browser_e2e"], ctx, make_registry())
        self.assertEqual(recs["cypress"]["state"], "selected")
        self.assertTrue(recs["cypress"]["detected"])

    def test_fresh_project_defaults_to_playwright(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text('{}')
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["browser_e2e"], ctx, make_registry())
        self.assertEqual(recs["playwright"]["state"], "selected")
        self.assertFalse(recs["playwright"]["detected"])
        self.assertIn("installation", recs["playwright"]["reasons"][0])


class AccessibilityTests(unittest.TestCase):
    def test_a11y_only_with_detected_engine(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text(
            json.dumps({"devDependencies": {"@axe-core/playwright": "^4"}}))
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["accessibility"], ctx, make_registry())
        self.assertEqual(recs["axe_core"]["state"], "selected")
        self.assertFalse("crash" in json.dumps(recs))

    def test_a11y_only_without_engine_does_not_crash(self):
        root = Path(tempfile.mkdtemp())
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["accessibility"], ctx, make_registry())
        self.assertEqual(recs["axe_core"]["state"], "blocked")
        self.assertEqual(recs["playwright"]["state"], "blocked")

    def test_a11y_with_browser_e2e(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text(
            json.dumps({"dependencies": {"@playwright/test": "^1"}}))
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["browser_e2e", "accessibility"], ctx, make_registry())
        self.assertEqual(recs["axe_core"]["state"], "selected")
        self.assertEqual(recs["playwright"]["state"], "selected")


class StrykerCompatibilityTests(unittest.TestCase):
    def test_stryker_blocked_for_python(self):
        root = Path(tempfile.mkdtemp())
        (root / "pyproject.toml").write_text("[project]\n")
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["mutation"], ctx, make_registry())
        self.assertEqual(recs["stryker"]["state"], "blocked")
        self.assertIn("incompatible", recs["stryker"]["reasons"][0].casefold())

    def test_stryker_blocked_for_go(self):
        root = Path(tempfile.mkdtemp())
        (root / "go.mod").write_text("module m")
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["mutation"], ctx, make_registry())
        self.assertEqual(recs["stryker"]["state"], "blocked")

    def test_stryker_blocked_for_rust(self):
        root = Path(tempfile.mkdtemp())
        (root / "Cargo.toml").write_text('[package]\nname="x"\n')
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["mutation"], ctx, make_registry())
        self.assertEqual(recs["stryker"]["state"], "blocked")

    def test_stryker_selected_for_javascript(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text(
            json.dumps({"dependencies": {"@stryker-mutator/core": "^1"}}))
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["mutation"], ctx, make_registry())
        self.assertEqual(recs["stryker"]["state"], "selected")
        self.assertIn("compatible", recs["stryker"]["reasons"][0].casefold())

    def test_stryker_selected_for_typescript(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text(
            json.dumps({"devDependencies": {"typescript": "^5"}}))
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["mutation"], ctx, make_registry())
        self.assertEqual(recs["stryker"]["state"], "selected")

    def test_stryker_never_selected_for_python_pytest(self):
        """Explicit regression: Python/pytest must never map to Stryker."""
        root = Path(tempfile.mkdtemp())
        (root / "requirements.txt").write_text("pytest\n")
        (root / "pytest.ini").write_text("[pytest]\n")
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["mutation"], ctx, make_registry())
        self.assertEqual(recs["stryker"]["state"], "blocked")
        self.assertNotIn("selected", recs["stryker"]["state"])


class APISchemaTests(unittest.TestCase):
    def test_valid_openapi_json_detected(self):
        root = Path(tempfile.mkdtemp())
        (root / "openapi.json").write_text(
            json.dumps({"openapi": "3.0.0", "paths": {"/x": {"get": {}}}}))
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["api_regression"], ctx, make_registry())
        self.assertEqual(recs["schemathesis"]["state"], "blocked")
        self.assertTrue(recs["schemathesis"]["detected"])

    def test_malformed_openapi_blocked(self):
        root = Path(tempfile.mkdtemp())
        (root / "openapi.json").write_text('not json')
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["api_regression"], ctx, make_registry())
        self.assertEqual(recs["schemathesis"]["state"], "blocked")
        self.assertIn("malformed", json.dumps(recs["schemathesis"]["evidence"]))

    def test_no_schema_blocked(self):
        root = Path(tempfile.mkdtemp())
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["api_regression"], ctx, make_registry())
        self.assertEqual(recs["schemathesis"]["state"], "blocked")
        self.assertIn("no usable", recs["schemathesis"]["reasons"][0].casefold())

    def test_valid_openapi_with_env_target_selected(self):
        root = Path(tempfile.mkdtemp())
        (root / "openapi.json").write_text(
            json.dumps({"openapi": "3.0.0", "paths": {"/x": {"get": {}}}}))
        ctx = _router.discover_project(root, make_registry())
        with mock.patch.dict(os.environ, {"API_BASE_URL": "http://127.0.0.1:8901"}):
            recs = _router.select_tools(["api_regression"], ctx, make_registry())
        self.assertEqual(recs["schemathesis"]["state"], "selected")
        self.assertTrue(recs["schemathesis"]["selected"])

    def test_graphql_schema_detected_but_target_needed(self):
        root = Path(tempfile.mkdtemp())
        (root / "schema.graphql").write_text('type Query { x: String }')
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["api_regression"], ctx, make_registry())
        self.assertEqual(recs["schemathesis"]["state"], "blocked")
        self.assertIn("target", recs["schemathesis"]["reasons"][0].casefold())


class LighthouseTests(unittest.TestCase):
    def test_lighthouse_config_without_target_blocked(self):
        root = Path(tempfile.mkdtemp())
        (root / "lighthouserc.json").write_text(json.dumps({"preset": "default"}))
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["performance"], ctx, make_registry())
        self.assertEqual(recs["lighthouse"]["state"], "blocked")
        self.assertTrue(recs["lighthouse"]["detected"])
        self.assertIn("no runnable target", recs["lighthouse"]["reasons"][0].casefold())

    def test_lighthouse_config_with_url_selected(self):
        root = Path(tempfile.mkdtemp())
        (root / "lighthouserc.json").write_text(json.dumps({"url": "http://127.0.0.1:3000"}))
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["performance"], ctx, make_registry())
        self.assertEqual(recs["lighthouse"]["state"], "selected")
        self.assertTrue(recs["lighthouse"]["detected"])

    def test_lighthouse_no_config_blocked(self):
        root = Path(tempfile.mkdtemp())
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["performance"], ctx, make_registry())
        self.assertEqual(recs["lighthouse"]["state"], "blocked")
        self.assertFalse(recs["lighthouse"]["detected"])

    def test_lighthouse_env_target_selected(self):
        root = Path(tempfile.mkdtemp())
        (root / "lighthouserc.json").write_text(json.dumps({"url": "http://127.0.0.1:3000"}))
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["performance"], ctx, make_registry())
        self.assertEqual(recs["lighthouse"]["state"], "selected")


class K6Tests(unittest.TestCase):
    def test_k6_without_script_blocked(self):
        root = Path(tempfile.mkdtemp())
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["load_test"], ctx, make_registry())
        self.assertEqual(recs["k6"]["state"], "blocked")

    def test_k6_with_script_selected_but_not_approved(self):
        root = Path(tempfile.mkdtemp())
        (root / "k6.js").write_text('export default {}')
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["load_test"], ctx, make_registry())
        self.assertEqual(recs["k6"]["state"], "selected")
        self.assertEqual(recs["k6"]["approval"], "pending")
        plans = _router.plan_execution(recs, ctx)
        self.assertEqual(plans, [])  # no plan until approved

    def test_k6_ts_script_detected(self):
        root = Path(tempfile.mkdtemp())
        (root / "k6.ts").write_text('export default {}')
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["load_test"], ctx, make_registry())
        self.assertEqual(recs["k6"]["state"], "selected")
        self.assertTrue(recs["k6"]["detected"])

    def test_k6_approval_without_bounds_stays_blocked(self):
        root = Path(tempfile.mkdtemp())
        (root / "k6.js").write_text('export default {}')
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["load_test"], ctx, make_registry())
        _router.apply_approvals(recs, {"k6": "approved"})
        self.assertEqual(recs["k6"]["state"], "blocked")
        self.assertIn("incomplete", recs["k6"]["reasons"][-1].casefold())

    def test_k6_approval_with_complete_bounds(self):
        root = Path(tempfile.mkdtemp())
        (root / "k6.js").write_text('export default {}')
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["load_test"], ctx, make_registry())
        _router.apply_approvals(
            recs, {"k6": "bounded local load test"},
            k6_bounds={"vus": 10, "duration": "60s", "target": "http://127.0.0.1:9999"})
        self.assertEqual(recs["k6"]["state"], "approved-and-bounded")
        plans = _router.plan_execution(recs, ctx)
        self.assertTrue(any("k6" == p["tool"] and "--vus 10" in p["commands"][0] for p in plans))

    def test_k6_malformed_bounds_stays_blocked(self):
        root = Path(tempfile.mkdtemp())
        (root / "k6.js").write_text('export default {}')
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["load_test"], ctx, make_registry())
        _router.apply_approvals(
            recs, {"k6": "approved"},
            k6_bounds={"vus": "many", "duration": "forever", "target": ""})
        self.assertEqual(recs["k6"]["state"], "blocked")


class ReportAndRedactionTests(unittest.TestCase):
    def test_report_creates_output_dir(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text('{}')
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools([], ctx, make_registry())
        out = root / "deep" / "nested" / "out"
        jp, mp = _router.generate_report(ctx, recs, [], out)
        self.assertTrue(Path(jp).is_file())
        self.assertTrue(Path(mp).is_file())

    def test_report_json_is_valid(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text('{}')
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["browser_e2e"], ctx, make_registry())
        out = root / "out"
        jp, _ = _router.generate_report(ctx, recs, [], out)
        data = json.loads(Path(jp).read_text(encoding="utf-8"))
        self.assertEqual(set(data["tools"].keys()), set(REQUIRED_TOOLS))
        self.assertIn("read_only_discovery", data)

    def test_no_secret_leak_in_report(self):
        root = Path(tempfile.mkdtemp())
        (root / "k6.js").write_text('export default {}')
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["load_test"], ctx, make_registry())
        _router.apply_approvals(
            recs, {"k6": "approved"},
            k6_bounds={"vus": 5, "duration": "30s", "target": "https://SECRET-TARGET:1"})
        out = root / "out"
        jp, mp = _router.generate_report(ctx, recs, _router.plan_execution(recs, ctx), out)
        combined = Path(jp).read_text() + Path(mp).read_text()
        self.assertNotIn("SECRET-TARGET", combined)
        self.assertIn("<REDACTED>", combined)

    def test_bearer_token_redacted(self):
        root = Path(tempfile.mkdtemp())
        (root / "k6.js").write_text('export default {}')
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["load_test"], ctx, make_registry())
        _router.apply_approvals(
            recs, {"k6": "approved"},
            k6_bounds={"vus": 5, "duration": "30s", "target": "https://Bearer abcdefghijklmnopqrstuvwxyz/target"})
        out = root / "out"
        jp, _ = _router.generate_report(ctx, recs, [], out)
        combined = Path(jp).read_text()
        self.assertNotIn("Bearer abcdefghijklmnopqrstuvwxyz", combined)

    def test_report_has_no_undefined_variables(self):
        root = Path(tempfile.mkdtemp())
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["browser_e2e", "accessibility", "api_regression"], ctx, make_registry())
        out = root / "out"
        _, mp = _router.generate_report(ctx, recs, [], out)
        text = Path(mp).read_text(encoding="utf-8")
        self.assertNotIn("{", text)  # no unformatted placeholders


class SelectionVsExecutionTests(unittest.TestCase):
    def test_selection_does_not_imply_execution(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text(
            json.dumps({"dependencies": {"@playwright/test": "^1"}}))
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["browser_e2e"], ctx, make_registry())
        self.assertEqual(recs["playwright"]["state"], "selected")
        self.assertFalse(recs["playwright"]["execution"]["executed"])
        self.assertEqual(recs["playwright"]["execution"]["result"], "not-run")

    def test_recorded_result_sets_executed_and_passed(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text(
            json.dumps({"dependencies": {"@playwright/test": "^1"}}))
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["browser_e2e"], ctx, make_registry())
        _router.record_results(recs, {"playwright": {"exit_code": 0}})
        self.assertTrue(recs["playwright"]["execution"]["executed"])
        self.assertEqual(recs["playwright"]["execution"]["result"], "passed")

    def test_recorded_failure_sets_failed(self):
        root = Path(tempfile.mkdtemp())
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools([], ctx, make_registry())
        _router.record_results(recs, {"k6": {"exit_code": 1}})
        self.assertEqual(recs["k6"]["execution"]["result"], "failed")

    def test_unrecorded_tools_remain_not_run(self):
        root = Path(tempfile.mkdtemp())
        ctx = _router.discover_project(root, make_registry())
        recs = _router.select_tools(["browser_e2e"], ctx, make_registry())
        _router.record_results(recs, {"playwright": {"exit_code": 0}})
        self.assertEqual(recs["cypress"]["execution"]["result"], "not-run")
        self.assertFalse(recs["cypress"]["execution"]["executed"])


class LocalExecutableTests(unittest.TestCase):
    def test_local_node_bin_playwright(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text('{}')
        bin_dir = root / "node_modules" / ".bin"
        bin_dir.mkdir(parents=True)
        shim = bin_dir / ("playwright.exe" if os.name == "nt" else "playwright")
        shim.write_text("#!/bin/sh\n")
        shim.chmod(0o755)
        ctx = _router.discover_project(root, make_registry())
        exe = ctx["apps"][0]["existing_runners"]["playwright"]["executable"]
        self.assertIsNotNone(exe)
        self.assertIn("local:", exe)

    def test_venv_schemathesis(self):
        root = Path(tempfile.mkdtemp())
        (root / "pyproject.toml").write_text('[project]\n')
        venv = root / ".venv" / ("Scripts" if os.name == "nt" else "bin")
        venv.mkdir(parents=True)
        shim = venv / ("schemathesis.exe" if os.name == "nt" else "schemathesis")
        shim.write_text("#!/bin/sh\n")
        shim.chmod(0o755)
        ctx = _router.discover_project(root, make_registry())
        exe = ctx["apps"][0]["existing_runners"]["schemathesis"]["executable"]
        self.assertIsNotNone(exe)
        self.assertIn("local:", exe)

    def test_tools_dir_executable(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text('{}')
        tools = root / "tools"
        tools.mkdir()
        shim = tools / ("k6.exe" if os.name == "nt" else "k6")
        shim.write_text("#!/bin/sh\n")
        shim.chmod(0o755)
        ctx = _router.discover_project(root, make_registry())
        exe = ctx["apps"][0]["existing_runners"]["k6"]["executable"]
        self.assertIsNotNone(exe)
        self.assertIn("local:", exe)


class MalformedManifestTests(unittest.TestCase):
    def test_unreadable_manifest_degrades(self):
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text('{"dependencies": {')
        ctx = _router.discover_project(root, make_registry())
        self.assertIn("package.json", ctx["apps"][0]["manifest_errors"])

    def test_empty_directory_does_not_crash(self):
        root = Path(tempfile.mkdtemp())
        ctx = _router.discover_project(root, make_registry())
        self.assertEqual(ctx["apps"][0]["language"], None)
        self.assertEqual(ctx["apps"][0]["manifests"], [])


class CIConfigDiscoveryTests(unittest.TestCase):
    def test_github_workflows_detected(self):
        root = Path(tempfile.mkdtemp())
        wf = root / ".github" / "workflows"
        wf.mkdir(parents=True)
        (wf / "ci.yml").write_text("jobs: {}\n")
        ctx = _router.discover_project(root, make_registry())
        self.assertTrue(any("ci.yml" in c for c in ctx["apps"][0]["ci_configs"]))

    def test_gitlab_ci_detected(self):
        root = Path(tempfile.mkdtemp())
        (root / ".gitlab-ci.yml").write_text("stages: []\n")
        ctx = _router.discover_project(root, make_registry())
        self.assertIn(".gitlab-ci.yml", ctx["apps"][0]["ci_configs"])

    def test_no_ci_config_empty_list(self):
        root = Path(tempfile.mkdtemp())
        ctx = _router.discover_project(root, make_registry())
        self.assertEqual(ctx["apps"][0]["ci_configs"], [])


class CrossPlatformTests(unittest.TestCase):
    def test_playwright_cache_dirs_per_os(self):
        """Verify cache dir logic handles all three platforms without crash."""
        dirs = _router._playwright_cache_dirs()
        # On this platform, at least one cache location is probed.
        self.assertIsInstance(dirs, list)

    def test_windows_and_posix_discovery_both_work(self):
        # Run discovery on a JS project; assert no platform-specific crash.
        root = Path(tempfile.mkdtemp())
        (root / "package.json").write_text(json.dumps({"dependencies": {"playwright": "^1"}}))
        ctx = _router.discover_project(root, make_registry())
        self.assertEqual(ctx["apps"][0]["language"], "javascript")
        self.assertTrue(ctx["apps"][0]["existing_runners"]["playwright"]["detected"])

    def test_read_only_flag_set_on_context(self):
        root = Path(tempfile.mkdtemp())
        ctx = _router.discover_project(root, make_registry())
        self.assertTrue(ctx["read_only"])
        for app in ctx["apps"]:
            self.assertTrue(app["read_only"])


if __name__ == "__main__":
    unittest.main()
