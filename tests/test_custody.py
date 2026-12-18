import json, os, re, sys, threading, unittest, urllib.request
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from custody_calendar.core import compute, grafico_svg
from custody_calendar.server import DEMO, make_server
from custody_calendar.web import PAGE
class Core(unittest.TestCase):
    def test_demo_223_balanced(self):
        r = compute(DEMO); self.assertEqual(r["days"], 28); self.assertEqual(len(r["entries"]), 28)
        self.assertEqual(r["nightsA"] + r["nightsB"], 28); self.assertEqual(r["holidaysPlaced"], 2)
        self.assertTrue(all(e["home"] == "B" for e in r["entries"] if e["holiday"]))
    def test_alternating_weeks(self):
        r = compute({"pattern": "alternating-weeks", "startDate": "2026-12-21", "days": 14})
        self.assertEqual((r["nightsA"], r["nightsB"], r["transitions"]), (7, 7, 1))
    def test_weekends(self):
        r = compute({"pattern": "weekends", "startDate": "2026-12-21", "days": 7})  # Mon..Sun
        self.assertEqual(r["nightsB"], 2)
    def test_validation(self):
        for bad in [{"pattern": "x"}, {"days": 0}, {"startDate": "21/12/2026"}, {"holidays": "x"}]:
            with self.assertRaises(ValueError): compute(bad)
    def test_grafico_deterministic(self):
        self.assertEqual(grafico_svg(), grafico_svg()); self.assertIn("ARA 1526", grafico_svg())
class I18n(unittest.TestCase):
    def test_selector_and_keys(self):
        for s in ['data-lang="en"', 'data-lang="pt"', 'data-lang="es"', "localStorage", "ara1526-lang"]:
            self.assertIn(s, PAGE)
        d = json.loads(re.search(r"/\*I18N_START\*/(.*)/\*I18N_END\*/", PAGE, re.S).group(1))
        self.assertEqual(sorted(d["en"]), sorted(d["pt"])); self.assertEqual(sorted(d["en"]), sorted(d["es"]))
    def test_readmes(self):
        root = os.path.join(os.path.dirname(__file__), "..")
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            t = open(os.path.join(root, f), encoding="utf-8").read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md", "assets/demo.gif"]:
                self.assertIn(link, t)
class Server(unittest.TestCase):
    def test_health_demo_post(self):
        srv = make_server(0); port = srv.server_address[1]
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        try:
            h = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/health"))
            self.assertEqual(h, {"ok": True, "agente": "ara1526", "porta": 15260})
            d = json.load(urllib.request.urlopen(f"http://127.0.0.1:{port}/api/demo"))
            req = urllib.request.Request(f"http://127.0.0.1:{port}/api/calendar",
                data=json.dumps(d["input"]).encode(), headers={"Content-Type": "application/json"})
            self.assertEqual(json.load(urllib.request.urlopen(req))["days"], 28)
        finally: srv.shutdown()
if __name__ == "__main__": unittest.main()
