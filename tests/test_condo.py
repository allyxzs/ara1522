import json
import os
import re
import sys
import threading
import unittest
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from condo_rules.core import analyze, demo_input, grafico_svg
from condo_rules.server import make_server
from condo_rules.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class CoreTest(unittest.TestCase):
    def test_demo(self):
        r = analyze(demo_input())
        self.assertEqual(r["metrics"][2]["value"], 2)          # fineable
        self.assertEqual(r["metrics"][3]["value"], 500.0)      # 300 + 200
        self.assertEqual(r["items"][0]["status"], "fine_s")
        self.assertEqual(r["items"][2]["status"], "unknown_s")
        self.assertIn("unknown_topic", r["warnings"])
        self.assertIn("appeal_window", r["warnings"])
    def test_within_warnings_no_fine(self):
        r = analyze({"rules": [{"topic": "pets", "fine": 150, "warnings_before_fine": 2, "severity": 1}],
                      "incidents": [{"topic": "pets", "count": 2}]})
        self.assertEqual(r["items"][0]["status"], "warning_s")
        self.assertEqual(r["metrics"][3]["value"], 0.0)
    def test_empty_incidents_raise(self):
        with self.assertRaises(ValueError):
            analyze({"rules": [], "incidents": []})
    def test_grafico_deterministic(self):
        r = analyze(demo_input())
        self.assertEqual(grafico_svg(r), grafico_svg(r))

class I18nTest(unittest.TestCase):
    def test_page_trilingual(self):
        for want in ('data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                     'localStorage.getItem("ara1522-lang")||"en"',
                     'localStorage.setItem("ara1522-lang"', '<html lang="en">'):
            self.assertIn(want, PAGE)
        m = re.search(r'<script id="i18n-data" type="application/json">(.*?)</script>', PAGE, re.S)
        self.assertIsNotNone(m)
        dicts = json.loads(m.group(1))
        self.assertEqual(sorted(dicts), ["en", "es", "pt"])
        for lang, d in dicts.items():
            self.assertEqual(sorted(d), sorted(dicts["en"]), lang)
            for k, v in d.items():
                self.assertTrue(v.strip(), f"{lang}.{k} empty")
    def test_readmes_link_each_other(self):
        files = ["README.md", "README.pt-BR.md", "README.es.md"]
        for f in files:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                text = fh.read()
            for other in files:
                if other != f:
                    self.assertIn(other, text[:1200], f"{f} must link {other}")
            self.assertIn("assets/demo.gif", text)
            self.assertIn("127.0.0.1:15220", text)

class ServerTest(unittest.TestCase):
    def test_http_api(self):
        server = make_server(0)
        port = server.server_address[1]
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health") as resp:
                self.assertEqual(json.load(resp), {"ok": True, "agente": "ara1522", "porta": 15220})
            with urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo") as resp:
                self.assertTrue(json.load(resp)["items"])
            with open(os.path.join(ROOT, "exemplo/regras.json"), "rb") as fh:
                body = fh.read()
            req = urllib.request.Request(f"http://127.0.0.1:{port}/api/explain", data=body,
                                         headers={"Content-Type": "application/json"})
            with urllib.request.urlopen(req) as resp:
                self.assertEqual(resp.status, 200)
            bad = urllib.request.Request(f"http://127.0.0.1:{port}/api/explain", data=b"{bad")
            with self.assertRaises(urllib.error.HTTPError) as ctx:
                urllib.request.urlopen(bad)
            self.assertEqual(ctx.exception.code, 400)
        finally:
            server.shutdown()

if __name__ == "__main__":
    unittest.main()
