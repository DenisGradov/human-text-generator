# Review words on a screen

Use this pass for a rendered interface, onboarding flow or typography request. Respect the requested scope. A copy-only edit can flag layout problems. Change components only when requested.

## Start with the first visit

1. Confirm the target surface, branch or version, language and user state. Record what you can actually see. Do not clear someone's data to simulate a first visit.
2. Before looking at product documentation, read the first viewport as a newcomer. What can I do here, what will it cost or require, and what happens next? Predict the result of the most prominent action. Follow it if permitted. Compare prediction and result, including Back, mistakes, success and returning visits.
3. Identify the decision in each state. Give the primary action visual priority. During a task that can be the answer choices. A large unrelated button can pull attention away. Keep sign-in, skip and exit findable when available. Disclose prerequisites before commitment.
4. For a sample, introduce the situation and a concrete task. Try to solve it without understanding the material. Remove unintended clues. Give a useful takeaway before asking for a commitment. Explain why the next step follows. Keep the underlying scoring and account rules intact.
5. For an independent walkthrough, if requested and available, give a fresh reviewer only the entry point, task and limits. Ask what they expect before each action. Separate observations, interpretations and proposals. Agent reviews do not establish how real users behave.

## Match the product

Inspect the actual components and rendered styles after fonts load. Compare a working sibling screen. Save reusable decisions in the project's design or writing guide, with the component or token names and scope. Keep project details out of the shared skill.

| Inspect | Decision |
| --- | --- |
| Brand, page title, body, example, action, helper | Map each role to the site's family, weight, size, line height and color. Reuse an existing role where possible. Give equivalent actions consistent labels, hit areas and emphasis. |
| Reading order | Check which element attracts attention first and whether the next action follows the relevant content. Keep labels and feedback close to their controls. Use a larger gap between groups than inside one. |
| Density | Cut duplicate instructions. Defer optional explanations. Keep consequences and required conditions visible. Check short and tall windows for content detached from the action. |
| Language | Check real Cyrillic, Latin, apostrophes, digits, diacritics and loaded fallback faces. Keep meaningful phrases together when feasible. Make room for translated labels, long names and dynamic counts. |
| Interaction | Test keyboard order, visible focus, back, error and success. Communicate outcomes in words as well as color. Ensure essential actions are reachable when text wraps or the keyboard opens. |

Prefer the site's spacing scale. A worked example, not a required scale: if a product uses 16/24 for body text, try that role for a new explanation before adding 15.5/22. Keep a question near its choices. If the heading wraps badly, shorten or rebalance it before shrinking the type. Avoid forced line breaks that only fit one width.

## Check the rendered result

For web, use these WCAG 2.2 AA checks where applicable. These are a subset, never a full accessibility certification.

- [Contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html). For ordinary text aim for at least 4.5:1. The 3:1 large-text threshold applies from 18 pt regular or 14 pt bold. Use actual foreground and composited background. Inspect placeholders and secondary links too. For two opaque sRGB colors, run `python3 scripts/contrast.py '#333333' '#ffffff'` in the skill folder. It compares with 4.5 unless given `--large`. It cannot inspect a page, transparency or gradients.
- [Reflow](https://www.w3.org/WAI/WCAG22/Understanding/reflow.html) and [resize](https://www.w3.org/WAI/WCAG22/Understanding/resize-text.html). Check ordinary vertical content at 320 CSS px wide and separately with text enlarged to 200%. Preserve content and actions. Also try the project's common width, a tall display and a short one.
- [Text spacing](https://www.w3.org/WAI/WCAG22/Understanding/text-spacing.html). Test user overrides together: line height 1.5, paragraph spacing 2em, letter spacing 0.12em and word spacing 0.16em. These are stress tests, not required defaults.
- [Targets](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html). Check 24 by 24 CSS px or a documented exception, including the spacing exception. Prefer comfortable larger controls where possible. For native interfaces verify platform scaling and touch behavior separately.

Use [USWDS typography](https://designsystem.digital.gov/components/typography/) for measure and grouping, [GOV.UK type scale](https://design-system.service.gov.uk/styles/type-scale/) for role consistency, [button guidance](https://design-system.service.gov.uk/components/button/) for priorities and [Apple onboarding](https://developer.apple.com/design/human-interface-guidelines/onboarding) for learning through action. Adapt the principles to the product.

Report the highest-impact blockers first. For each, include the state, observed problem, consequence, change and retest result. Compare the same state and viewport before and after. Separate measured results from recommendations. With only strings or screenshots, say what remains unverified. A passing copy check cannot assess layout.
