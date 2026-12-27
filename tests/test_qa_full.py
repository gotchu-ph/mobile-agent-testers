"""Full-QA 10-device plan scaffolding: manifest, per-persona briefs, coverage checker."""
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GOTCHU = ROOT.parent
MANIFEST = GOTCHU / "_docs" / "full-qa-scenarios.json"
WORKFLOW = (ROOT / ".github/workflows/agent-testers.yml").read_text(encoding="utf-8")


def matrix(platform, personas, cwd=ROOT, **env):
    full_env = dict(os.environ, PLATFORM=platform, PERSONAS=personas, **env)
    return subprocess.run([sys.executable, str(ROOT / "scripts/matrix.py")], cwd=cwd, env=full_env, capture_output=True, text=True)


class FullQaManifest(unittest.TestCase):
    def setUp(self):
        if not MANIFEST.exists():
            self.skipTest("full-QA manifest is outside the harness repo")
        self.manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.personas = {p["id"]: p for p in json.loads((ROOT / "personas.json").read_text(encoding="utf-8"))}

    def test_ten_slots_six_partner_four_customer_unique_phones(self):
        slots = self.manifest["slots"]
        self.assertEqual(len(slots), 10)
        self.assertEqual(sum(1 for s in slots if s["app"] == "partner"), 6)
        self.assertEqual(sum(1 for s in slots if s["app"] == "customer"), 4)
        phones = [s["phone"] for s in slots]
        self.assertEqual(len(set(phones)), 10)
        admin_phone = self.manifest["admin"]["phone"]
        self.assertNotIn(admin_phone, phones)
        for slot in slots:
            p = self.personas[slot["id"]]
            self.assertEqual(p["test_phone"], slot["phone"])
            self.assertIn("theme", p["device"])
        for slot in slots:
            for wave in ("wave_a", "wave_b"):
                self.assertTrue((ROOT / slot[wave]).exists(), slot[wave])

    def test_manifest_declares_owner_and_invite_phones(self):
        owners = {v["phone"] for v in self.manifest.get("fixture_owners", {}).values()}
        self.assertEqual(len(owners), 5)
        self.assertNotIn(self.manifest["admin"]["phone"], owners)
        new_slot = next(s for s in self.manifest["slots"] if s["id"] == "p-qa-new")
        self.assertEqual(new_slot.get("invited_phone"), "+639171234607")

    def test_coverage_checker_passes_and_generates_matrix(self):
        out = GOTCHU / "_docs" / "full-qa-coverage.md"
        res = subprocess.run([sys.executable, str(ROOT / "scripts/qa/check_coverage.py"), "--root", str(GOTCHU), "--out", str(out)], capture_output=True, text=True)
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        self.assertIn("covered=", res.stdout)
        self.assertIn("errors=0", res.stdout)
        text = out.read_text(encoding="utf-8")
        self.assertIn("p-qa-owner-a", text)
        self.assertIn("/service/", text)


class PerPersonaBriefs(unittest.TestCase):
    def test_matrix_brief_and_action_budget_maps(self):
        with tempfile.TemporaryDirectory() as tmp:
            pfile = Path(tmp) / "personas.json"
            pfile.write_text(json.dumps([
                {"id": "p1", "platform": "android", "device": {}},
                {"id": "p2", "platform": "android", "device": {}},
            ]), encoding="utf-8")
            maps = {"BRIEF_MAP": json.dumps({"p1": "briefs/full-qa/p1-a.md"}), "ACTION_BUDGET_MAP": json.dumps({"p1": 110})}
            out = matrix("android", "p1,p2", cwd=tmp, **maps)
            self.assertEqual(out.returncode, 0, out.stderr)
            rows = json.loads(out.stdout.strip().split("=", 1)[1])
            self.assertEqual(rows[0]["brief"], "briefs/full-qa/p1-a.md")
            self.assertEqual(rows[0]["action_budget"], 110)
            self.assertEqual(rows[1]["brief"], "")
            self.assertEqual(rows[1]["action_budget"], "")

    def test_matrix_rejects_bad_brief_or_budget(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "personas.json").write_text(json.dumps([{"id": "p1", "platform": "android", "device": {}}]), encoding="utf-8")
            for env in (
                {"BRIEF_MAP": json.dumps({"p1": "../evil.md"})},
                {"BRIEF_MAP": "{not-json"},
                {"ACTION_BUDGET_MAP": json.dumps({"p1": 0})},
                {"ACTION_BUDGET_MAP": json.dumps({"p1": True})},
            ):
                out = matrix("android", "p1", cwd=tmp, **env)
                self.assertNotEqual(out.returncode, 0, env)
            default = matrix("android", "p1", cwd=tmp, BRIEF_MAP="AGENT_BRIEF.md")
            self.assertEqual(default.returncode, 0, default.stderr)

    def test_workflow_wires_brief_map_action_budget_within_input_limit(self):
        for token in ("BRIEF_MAP: ${{ inputs.brief }}", "matrix.brief ||", "ACTION_BUDGET: ${{ matrix.action_budget || '' }}", "max-parallel: 10"):
            self.assertIn(token, WORKFLOW)
        dispatch = WORKFLOW.split("workflow_dispatch:", 1)[1].split("\npermissions:", 1)[0]
        inputs = re.findall(r"^      ([a-z_]+):\s*$", dispatch, re.M)
        self.assertTrue(inputs)
        self.assertLessEqual(len(inputs), 25)
        self.assertNotIn("brief_map", inputs)
        self.assertNotIn("action_budget_map", inputs)
        run_agent = (ROOT / "scripts/android/run_agent.sh").read_text(encoding="utf-8")
        self.assertIn("ACTION_BUDGET", run_agent)
        self.assertIn("BUDGET_NOTE", run_agent)


if __name__ == "__main__":
    unittest.main()
