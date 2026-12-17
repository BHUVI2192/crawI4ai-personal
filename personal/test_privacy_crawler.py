import unittest
from privacy_crawler import Page, candidates, discover, evidence, normalize, policy_like

class CrawlerTests(unittest.IsolatedAsyncioTestCase):
    def test_normalize(self):
        self.assertEqual(normalize("example.com/privacy#test"), "https://example.com/privacy")
        for bad in ["file:///etc/passwd", "https://user:pass@example.com"]:
            with self.assertRaises(ValueError):
                normalize(bad)

    def test_discovery(self):
        page = Page("https://example.com/", "Home", "Home",
                    '<a href="/legal/pp">Privacy Policy</a><a href="https://other.test/privacy">Privacy</a>')
        local, external = candidates(page)
        self.assertEqual(local[0], "https://example.com/legal/pp")
        self.assertEqual(external, ["https://other.test/privacy"])

    async def test_crawl(self):
        policy = "# Privacy Policy\n" + "We collect personal information and may share it with third parties. Cookies help analytics.\n" * 12
        calls = []
        async def fetch(url):
            calls.append(url)
            if url.endswith("/"):
                return Page(url, "Home", "Welcome", '<a href="/privacy">Privacy Policy</a>')
            return Page(url, "Privacy Policy", policy)
        pages, failures, external = await discover("https://example.com/", fetch, 2, 0)
        self.assertEqual(len(pages), 1)
        self.assertEqual(len(calls), 2)
        self.assertFalse(failures)
        self.assertTrue(evidence(policy)["cookies and tracking"])
        self.assertFalse(policy_like(Page("https://example.com", "Home", "# Home\n" + policy.split("\n", 1)[1])))

if __name__ == "__main__":
    unittest.main()
