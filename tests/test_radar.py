
import sys, unittest
sys.path.insert(0,"src")
from skopos.radar import classify, enrich, report
class RadarTests(unittest.TestCase):
    def repo(self): return {"full_name":"a/agent","html_url":"https://github.com/a/agent","description":"An autonomous AI agent framework for developers","stargazers_count":500,"forks_count":20,"language":"Python","created_at":"2026-12-01T00:00:00Z","license":{"spdx_id":"MIT"},"topics":["agent"]}
    def test_classify(self): self.assertEqual(classify("autonomous agent")[0],"agents")
    def test_enrich_bilingual(self):
        x=enrich(self.repo()); self.assertTrue(x["what_ar"]); self.assertTrue(x["what_en"]); self.assertGreater(x["score"],50)
    def test_report(self):
        text=report({"generated":"2026-12-28","total_found":1,"items":[enrich(self.repo())]})
        self.assertIn("ما هي؟",text); self.assertIn("What:",text)
if __name__=="__main__": unittest.main()
