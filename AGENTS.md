# Human Text Generator for agents

Use this skill when someone asks you to write, translate, edit or audit Ukrainian or English product text. For a marketing brief, follow the marketing route in SKILL.md and its references/marketing.md. Preserve blind-edit constraints. The agent writes and reviews the words. The Python script checks a batch of interface strings locally.

## Start here

- In this repository, read [SKILL.md](skills/human-text-generator/SKILL.md) and [the style guide](skills/human-text-generator/references/style.md).
- In a project with the skill installed, use `$human-text-generator` or read `.agents/skills/human-text-generator/SKILL.md` and its `references/style.md`. Start in the target project's root. Follow its instructions and writing guide. Read `.human-text-generator.json` if present. Default to Ukrainian and «ти» if no language or register is specified.
- For a blind edit, rely on the supplied text, the stated constraints and the general style rules. Skip project research. For a review or draft, return the text in chat and leave application files untouched.
- If asked to install the skill, run `python3 install.py /path/to/project` from this checkout. For an existing managed copy use `--update`. Stop on local edits and report them. Keep project profiles, actual user text and private examples in the target project.
- When setting up a project's writing style, use the [profile setup guide](skills/human-text-generator/references/style.md#establish-a-project-voice). Verify the saved settings from the target project's root before reporting success.

For onboarding or a rendered UI, follow the [screen review guide](skills/human-text-generator/references/screens.md). Compare the actual view with the intended next step. Save project typography choices in the project guide. The string checker cannot assess a screen.

## Write and verify

1. Identify the speaker, audience, screen state and available actions. Keep known facts, conditions, names, numbers, placeholders and negations. Flag missing facts that would change the message. Avoid guessing causes, outcomes or deadlines.
2. Keep a good original. When you edit, read the result in context with the next line or button. Keep details that change the reader's decision, even if they take another sentence. Follow the examples in the skill's style guide for ambiguity and dialogue. Check Ukrainian verbs and pronouns against the chosen register. Use sentence case and only the ASCII hyphen `-` for a dash.
3. For interface work, check related strings together. Give each a unique id, kind and text. Include source for placeholders and reuse an action id for identical actions. Use the style guide for dialogue and quotes. From an installed project's root, run this example with Python 3.9 or later, replacing the sample with your draft.

```sh
python3 .agents/skills/human-text-generator/scripts/check_copy.py <<'JSON'
[
  {"id":"cart.empty","kind":"message","text":"У кошику поки нічого немає."},
  {"id":"cart.open","kind":"button","action":"open_catalog","text":"Перейти до каталогу"}
]
JSON
```

4. Exit 1 means review the findings and rerun. Exit 2 means fix the input or profile. Exit 0 still calls for a human reading. Check the actual state, the rhythm, the translated meaning and the rendered variables. If execution is unavailable, state what you checked manually.
5. For a rewrite, return the clean text. For an audit, give the original, a proposed revision and one concrete reason per change. Keep unresolved questions separate. Do not edit the application or publish text without a request.

## Example audit

The brief confirms a failed upload and a working retry button. The project uses «ти».

| Original | Suggested | Why |
| --- | --- | --- |
| Завантаження файлу не було успішно здійснено. | Не вдалося завантажити файл. | Names the failed action directly. |
| Повторіть спробу. | Спробувати ще раз | Uses an action label without a formal command or final period. |

The cause is unknown. Leave out claims about the connection or file size.

## Maintaining the skill

Keep the skill self-contained. Keep both copies of the MIT license identical so that installed copies retain attribution. Add a passing example and a failing example for a new check. Run both commands from this repository before reporting a change as tested.

```sh
python3 -m unittest discover -s tests
python3 skills/human-text-generator/scripts/check_copy.py --profile examples/formal.json examples/strings.json
```
