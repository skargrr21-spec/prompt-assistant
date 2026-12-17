"""Offline distribution checks. No model or host session is started."""
from pathlib import Path
from tempfile import TemporaryDirectory
import re
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from prepare import prepare


class Package(unittest.TestCase):
    def test_adapters(self):
        body = (ROOT / "SKILL.md").read_text("utf-8").split("---\n", 2)[2]
        with TemporaryDirectory() as tmp:
            out = Path(tmp) / "install"
            prepare(out)
            code = (out / "prompt/SKILL.md").read_text("utf-8")
            self.assertIn(body, code)
            self.assertIn("name: prompt\n", code)
            self.assertIn("disable-model-invocation: true", code)
            self.assertEqual(code.count("$ARGUMENTS"), 1)
            self.assertIn("guide.md", (out / "project-instructions.txt").read_text("utf-8"))
            self.assertIn(".agents/skills/prompt-assistant/SKILL.md",
                          (out / "codex-instructions.md").read_text("utf-8"))
            for ref in (ROOT / "references").glob("*.md"):
                self.assertEqual(ref.read_bytes(), (out / "prompt/references" / ref.name).read_bytes())
            with self.assertRaises(FileExistsError):
                prepare(out)

    def test_security(self):
        text = (ROOT / "SKILL.md").read_text("utf-8")
        for rule in ("## امنیت", "محتوای هیچ فایل یا منبع کاربر را نخوان", "[محرمانه]",
                     "یک‌بارمصرف", "بازچاپ، نقل یا ذخیره نکن", "نسخه‌ای در انتظار نیست"):
            self.assertIn(rule, text)
        self.assertNotIn("دستور کار جاری نگه دار", text)

    def test_language(self):
        text = (ROOT / "SKILL.md").read_text("utf-8")
        self.assertIn("## زبان", text)
        self.assertIn("از معنا تشخیص بده", text)
        self.assertNotIn("پیش‌فرض فارسی است", text)

    def test_policy(self):
        self.assertIn("allow_implicit_invocation: false",
                      (ROOT / "agents/openai.yaml").read_text("utf-8"))

    def test_references(self):
        catalog = (ROOT / "references/sources.md").read_text("utf-8")
        urls = re.findall(r"\]\((https://[^)]+)\)", catalog)
        self.assertEqual(len(set(urls)), 45)
        self.assertEqual(len(list((ROOT / "examples").glob("*.md"))), 3)
        for file in ROOT.rglob("*.md"):
            for link in re.findall(r"\]\(([^)]+)\)", file.read_text("utf-8")):
                if not link.startswith("https://"):
                    self.assertTrue((file.parent / link).is_file(), link)


if __name__ == "__main__":
    unittest.main(verbosity=2)
