# Style and checks

Use sentence case. Write complete messages with punctuation and a direct question with one question mark. Start labels with a capital and omit their final period. Keep abbreviations, proper names, variables and literal quotations intact. Prefer a period or conjunction to an interruption. If a dash is necessary, only the ASCII hyphen U+002D is allowed. Use one space on each side for a pause and none in a compound or number range.

For Ukrainian UI, keep one form of address throughout the project, including verbs without a pronoun. Use lowercase pronouns inside a sentence, capitalizing naturally at the beginning. Use «» for Ukrainian quotations, ’ for the Ukrainian apostrophe and a straight apostrophe for new English contractions. Preserve authentic quotes. Do not change the interpersonal relationship inside a dialogue or example to match the interface.

## Project profile

Read `.human-text-generator.json` from the target project's root. Omitted values default to Ukrainian, informal address, no preferred words and no brand-specific voice.

```json
{
  "language": "uk",
  "address": "ви",
  "voice": "Спокійний сервіс для дорослих. Пояснюйте, що відбудеться після вибору.",
  "terms": {"оберіть": "виберіть"}
}
```

The agent uses voice. The checker uses language (uk or en), Ukrainian address (ти or ви) and terms (lowercase Ukrainian word to preferred word, without chains). Supply only known, consistent settings. When the user's request conflicts with the profile, report the mismatch separately instead of silently rewriting project settings.

## Batch

Send a UTF-8 JSON array to the script via stdin or a file. Run from the project root with `python3 .agents/skills/human-text-generator/scripts/check_copy.py`. Use `--profile PATH` for another profile. The script never writes files. Do not send private text to third-party services.

```json
[
  {"id":"start","kind":"button","action":"begin","text":"Почати"},
  {"id":"prompt","kind":"question","text":"Продовжити?"},
  {"id":"time","kind":"message","text":"Зустріч почнеться о {time}.","source":"Початок о {time}."},
  {"id":"uk1","kind":"dialogue","scene":"shop.pair1","address":"ви","text":"Це ваше замовлення?"},
  {"id":"en1","lang":"en","kind":"dialogue","text":"Is this your order?"}
]
```

Every item needs a unique id, kind and text. Optional fields:

- lang overrides the project language for a row. English receives basic punctuation and structure checks only.
- source compares counts and spelling of placeholders such as `{name}` and `{{user.name}}`. Other template syntaxes require separate review.
- action is a shared identifier for identical actions within the same language and kind.
- scene identifies a pair of speakers. Ukrainian dialogue requires both scene and address. Set address for the rest of the interface only in the project profile.
- quotes lists exact quoted spans or proper names, such as `["Олена"]`, that may need different capitalization or address. Each must be part of the text. Do not mask an entire string. Dash and placeholder checks still apply.

| Kind | Usage |
|---|---|
| button, label, title, counter | Short UI text without terminal punctuation |
| question | Standalone question ending with ? |
| message, instruction, hint, feedback | Complete sentences |
| dialogue | A speaker's complete line |
| fragment | A genuine fragment, for example a vocabulary item |

Exit 0 means no findings, 1 means review the flagged strings, 2 means invalid input or configuration. The vocabulary and verb lists are finite. The checker cannot establish that a statement is true, the writing sounds natural or every grammatical form is appropriate. Review the rendered text, plural forms and role changes separately.
