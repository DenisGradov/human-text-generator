"""Standard library checks for the packaged skill."""
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
NAME = "human-text-generator"
SCRIPT = ROOT / "skills" / NAME / "scripts" / "check_copy.py"
check = runpy.run_path(str(SCRIPT))["check"]


def row(text, kind="message", key="test", **fields):
    return dict(id=key, kind=kind, text=text, **fields)


def codes(rows, profile=None):
    return {issue[1] for issue in check(rows, profile)}


class Style(unittest.TestCase):
    def test_address_in_context(self):
        formal = {"address": "ви"}
        for text, kind in [
            ("Зберегти зміни", "button"), ("Зміни збережено.", "message"),
            ("Зміни не збережено.", "message"), ("Перевірте назви файлів.", "instruction"),
            ("Перегляньте переклади слів.", "instruction"),
        ]:
            with self.subTest(text=text):
                self.assertFalse(check([row(text, kind)], formal))
        for text in ("Зміни пароль.", "Назви файл.", "Переклади речення.",
                     "Увійди в профіль.", "Збережіть зміни й завантаж файл."):
            with self.subTest(text=text):
                self.assertIn("address", codes([row(text)], formal))
        for text in ("Вибери файл і завантажте його.", "Увійдіть у профіль.",
                     "Якщо забули пароль, відновіть його."):
            with self.subTest(text=text):
                self.assertIn("address", codes([row(text)]))
        self.assertFalse(check([row("Вибери файл і завантаж його.")]))

    def test_wording_review(self):
        for text, lang in [
            ("На даний момент звіт недоступний.", "uk"),
            ("Можеш здійснити перевірку відповіді.", "uk"),
            ("З метою здійснення оплати введи код.", "uk"),
            ("At this point in time, the report is unavailable.", "en"),
            ("Sign in in order to be able to edit.", "en"),
        ]:
            with self.subTest(text=text):
                self.assertIn("wording-review", codes([row(text, lang=lang)]))
        for item in [row("Зараз звіт недоступний."), row("Перевір відповідь."),
                     row("Sign in to edit.", lang="en"),
                     row("Знайди фразу «на даний момент».", quotes=["на даний момент"]),
                     row("At this point in time, yes.", "dialogue", lang="en")]:
            self.assertFalse(check([item]))

    def test_sentence_boundaries(self):
        for text in ("До зустрічі 2 хв. Можеш ще попрацювати.",
                     "Залишилося 2 хв. до зустрічі.", "Можеш повернутися пізніше."):
            self.assertFalse(check([row(text)]))
        for text in ("Ти можеш Повернутися пізніше.", "Готово.\u00a0спробуй знову.",
                     "Готово. - далі."):
            self.assertIn("case", codes([row(text)]))
        for text in ("Write to support@example.com.", "Open report.pdf.", "Done. Try again."):
            self.assertFalse(check([row(text, lang="en")]))
        self.assertIn("separator", codes([row("Done.try again.", lang="en")]))

    def test_project_voice(self):
        for addr, allowed, denied in [
            ("ти", "Вибери файл.", "Виберіть файл."),
            ("ви", "Виберіть файл.", "Вибери файл."),
        ]:
            with self.subTest(addr=addr):
                self.assertFalse(check([row(allowed)], {"address": addr}))
                self.assertIn("address", codes([row(denied)], {"address": addr}))
        self.assertIn("term", codes([row("Обери файл.")], {"terms": {"обери": "вибери"}}))
        self.assertFalse(check([row("Обери файл.")]))

    def test_dialogue_and_quote(self):
        a = row("Ви тут?", "dialogue", scene="shop", address="ви")
        b = row("Ти тут?", "dialogue", key="reply", scene="shop", address="ти")
        self.assertFalse(check([a]))
        self.assertIn("scene", codes([a, b]))
        self.assertFalse(check([row("Знайди фразу «Ви тут?»", quotes=["Ви тут?"])]))
        with self.assertRaises(ValueError):
            check([row("Ви тут?", quotes=["Ви тут?"])])

    def test_format(self):
        for text, kind, expected in [
            ("Далі.", "button", "ending"), ("Нові Файли", "title", "title-case"),
            ("ви тут?", "question", "case"), ("Тут Твій файл.", "hint", "pronoun-case"),
            ("Тут  файл.", "message", "spacing"), ("Оплата.готово.", "message", "separator"),
            ("Невже??", "question", "punctuation"), ("Усе добре!", "message", "tone"),
            ("З'єднай.", "instruction", "apostrophe"),
        ]:
            with self.subTest(text=text):
                self.assertIn(expected, codes([row(text, kind)]))
        for char in (0x2013, 0x2014, 0x2011, 0x2212, 0xAD):
            self.assertIn("dash", codes([row("X " + chr(char) + " Y.")]))
        self.assertFalse(check([row("Будь-який файл."), row("Start", "button", "en", lang="en")]))

    def test_placeholders(self):
        for t in ("{n}.", "{{n}} {n}.", "{n} {m}."):
            self.assertIn("variables", codes([row(t, source="{n} {n}.")]))
        self.assertFalse(check([row("Ready {{user.id}}.", source="{{user.id}}", lang="en")]))
        self.assertIn("braces", codes([row("Ready {name.", lang="en")]))

    def test_actions(self):
        a, b = [row(t, "button", t, action="save") for t in ("Зберегти", "Записати")]
        self.assertIn("consistency", codes([a, b]))

    def test_bad_input(self):
        for rows in ([], [row("A."), row("B.")], [row("A.", address="ви")], [row("A.", "bad")]):
            with self.assertRaises(ValueError):
                check(rows)
        for cfg in ({"language": "xx"}, {"adress": "ви"}, {"terms": {"a": "x"}}):
            with self.assertRaises(ValueError):
                check([row("A.")], cfg)

    def test_upgrade_preserves_attribution_and_local_edits(self):
        installer = runpy.run_path(str(ROOT / "install.py"))
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            dest = project / ".agents/skills" / NAME
            for name in installer["LEGACY_FILES"]:
                path = dest / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes((ROOT / "skills" / NAME / name).read_bytes())
            stamp = installer["fingerprint"](dest, installer["LEGACY_FILES"])
            (dest / installer["STAMP"]).write_text(stamp)
            original = (dest / "SKILL.md").read_bytes()
            (dest / "SKILL.md").write_text("local edit")
            with self.assertRaisesRegex(ValueError, "Local edits"):
                installer["install"](project, update=True)
            self.assertEqual((dest / "SKILL.md").read_text(), "local edit")
            (dest / "SKILL.md").write_bytes(original)
            installer["install"](project, update=True)
            self.assertEqual((dest / "LICENSE").read_bytes(), (ROOT / "LICENSE").read_bytes())
            (dest / "LICENSE").write_text("local notice")
            with self.assertRaisesRegex(ValueError, "Local edits"):
                installer["install"](project, update=True)

    def test_install_and_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp)
            profile = project / f".{NAME}.json"
            profile.write_bytes((ROOT / "examples/formal.json").read_bytes())
            cmd = [sys.executable, str(ROOT / "install.py"), tmp]
            subprocess.run(cmd, check=True, capture_output=True)
            installed = project / ".agents/skills" / NAME / "scripts/check_copy.py"
            self.assertEqual(installed.read_bytes(), SCRIPT.read_bytes())
            self.assertEqual((installed.parents[1] / "LICENSE").read_bytes(),
                             (ROOT / "LICENSE").read_bytes())
            for data, code in [((ROOT / "examples/strings.json").read_text(), 0),
                               (json.dumps([row("Вибери файл.")]), 1), ("[]", 2),
                               ('[{"id":"a","id":"b","kind":"label","text":"OK"}]', 2)]:
                result = subprocess.run([sys.executable, str(installed)], cwd=tmp, input=data,
                                        text=True, capture_output=True)
                self.assertEqual(result.returncode, code, result.stderr)
            installed.write_text("# local edit")
            self.assertNotEqual(subprocess.run(cmd + ["--update"], capture_output=True).returncode, 0)
            self.assertEqual(installed.read_text(), "# local edit")
            self.assertEqual(profile.read_bytes(), (ROOT / "examples/formal.json").read_bytes())


if __name__ == "__main__":
    unittest.main()
