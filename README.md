# Human Text Generator

A writing skill for AI agents, with a local Python checker for product text. Use it to draft an empty state, edit a conversation or check a release for inconsistent labels. The agent writes the text. Python checks the strings without sending them anywhere.

The skill supports Ukrainian and English. Ukrainian has additional checks for forms of address, preferred words and punctuation. English receives basic punctuation, placeholder and consistency checks.

Agents can start with [AGENTS.md](AGENTS.md) for the workflow, a worked example and a local check.

## Try it in a project

Use Python 3.9 or later. No Python packages, API keys or model downloads are required for the checker. Generation requires a compatible AI agent.

```sh
git clone https://github.com/DenisGradov/human-text-generator.git
cd human-text-generator
python3 -m unittest discover -s tests
python3 skills/human-text-generator/scripts/check_copy.py --profile examples/formal.json examples/strings.json
python3 install.py /path/to/your-project
```

The installer copies the [skill](skills/human-text-generator/SKILL.md) into `.agents/skills/human-text-generator` inside the target project. It does not change application code, project instructions or settings. Review and track the installed files if the team should use the same version. In Codex, invoke `$human-text-generator`. For an agent without skill discovery, point it to the installed SKILL.md and its references.

Example request:

> Use $human-text-generator to rewrite this checkout message in Ukrainian. The item is still in the cart. Payment was not taken. A retry button is available. Give me the message and the button label.

Possible result:

> Оплата не пройшла. Гроші не списано, товар залишився в кошику.
>
> **Спробувати ще раз**

The details about the payment and cart come from the request. Without those facts, the agent should flag them for review.

## Keep the voice in the project

Create `.human-text-generator.json` in the target project's root. For example, [formal.json](examples/formal.json) uses «ви» for a library. Without a profile the default is Ukrainian with «ти». For English, set `"language": "en"`. You can still mix languages in a batch by setting lang per row.

The agent reads voice and the target project's writing guide. The checker reads the default language, Ukrainian address and preferred words. Keep sensitive examples and business-specific rules in the target project. For consistent application, add a short instruction to that project's AGENTS.md or CLAUDE.md:

> For user-facing text, use .agents/skills/human-text-generator/SKILL.md with .human-text-generator.json and our writing guide. Read the actual screen state before promising what happens next.

## Run checks without an agent

From the target project root:

```sh
python3 .agents/skills/human-text-generator/scripts/check_copy.py strings.json
```

The checker accepts a JSON array from a file or stdin. See the [schema and style rules](skills/human-text-generator/references/style.md) and [sample batch](examples/strings.json). Exit 0 means no findings, 1 means review the flagged strings, 2 means invalid input. It never rewrites files. It does not parse source code, render screens, guarantee grammar or verify business claims.

## Update

Review upstream changes in the cloned repository. From that checkout, run `python3 install.py --update /path/to/your-project`. The installer refuses to overwrite an unmanaged or locally modified skill. The project profile remains separate. For a reproducible installation, use a reviewed Git commit and keep the installed version under version control.

## License and attribution

Copyright (c) 2026 DenisGradov. Released under the [MIT License](LICENSE). Keep the copyright and permission notices in copies or substantial portions of the software. The installer includes the license in the skill directory.
