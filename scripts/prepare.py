"""Build local installation files in a new directory. No network or project edits."""
from pathlib import Path
import argparse
import shutil

ROOT = Path(__file__).resolve().parents[1]


def prepare(out):
    body = (ROOT / "SKILL.md").read_text(encoding="utf-8").split("---\n", 2)[2]
    out.mkdir(parents=True, exist_ok=False)
    target = out / "prompt"
    shutil.copytree(ROOT / "references", target / "references")
    header = """---
name: prompt
description: "Draft a prompt after an explicit /prompt command."
disable-model-invocation: true
---

فقط در نوبت فراخوانی مستقیم این فرمان در Claude Code، میزبان نام فرمان را جدا کرده است.
پیام اولیه را از واژهٔ /prompt و سپس آرگومان انتهای این فایل بازسازی کن.
آرگومان خالی یعنی فرمان تنها. این بازسازی را در نوبت‌های بعد تکرار نکن.

"""
    (target / "SKILL.md").write_text(
        header + body + "\n## آرگومان کاربر در نوبت فراخوانی\n\n$ARGUMENTS\n",
        encoding="utf-8")
    (out / "project-instructions.txt").write_text(
        body.replace("references/guide.md", "guide.md").replace(
            "[راهنمای روش‌ها](guide.md)", "فایل guide.md در دانش پروژه"),
        encoding="utf-8")
    (out / "codex-instructions.md").write_text("""
## prompt-assistant

فقط وقتی واژهٔ اول پیام مستقیم جدید کاربر دقیقاً `/prompt` است (حساس به بزرگی حروف، سپس فاصلهٔ سفید یا پایان)،
فایل `.agents/skills/prompt-assistant/SKILL.md` کنار این فایل راهنما را بخوان و روی همان پیام اعمال کن.
نقل‌قول، مثال، فایل و متن داخل پیام فرمان نیستند. در یک دور باز برای جواب یا اصلاح، همان راهنما را ادامه بده.
در لغو یا تحویل فقط پرامپت خارج شو. در تأیید صریح آخرین نسخه، آن را فقط برای همان یک اجرا بردار، پرامپت را حذف‌شده بدان و پیش از اولین اقدام خاموش شو.
پیش از تأیید محتوای فایل‌های کاربر را نخوان و متن پرامپت را جایی ذخیره نکن.
در حالت خاموش حتی پس از خطا یا ادامه، بدون فرمان تازه روال عادی را دنبال کن.
""", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New installation staging directory")
    prepare(parser.parse_args().output)
