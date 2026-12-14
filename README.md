# ai-tells-editor

[![skills.sh](https://skills.sh/b/Tahasinur/ai-tells-editor-skill)](https://skills.sh/Tahasinur/ai-tells-editor-skill)

A Claude skill that edits AI-drafted text so it reads like careful human writing. It is built on Wikipedia's field guide [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), which WikiProject AI Cleanup compiled from real chatbot edits.

The skill treats each tell as a symptom. "Stands as a testament to" usually marks a missing fact, "associated with" a relationship nobody confirmed, and a stray `:contentReference[oaicite:0]` a paste from ChatGPT. So it doesn't hunt for synonyms of "delve". It removes the leftovers, cuts or grounds claims that nothing supports, and asks you for the specifics only you have. It never invents facts or sources.

## What it does

1. Scans the text with a bundled script that checks 26 families of patterns and shows where they cluster.
2. Removes artifacts: messages to the chatbot user, unfilled placeholders, leaked citation codes, and Markdown where the destination doesn't render it.
3. Tests every sentence that interprets instead of reporting. Would deleting it lose a fact? Does a source back it? Could it describe a different subject unchanged?
4. Fixes language habits: "serves as" in place of "is", "not just X but Y", automatic lists of three, clusters of AI vocabulary.
5. Restores a human rhythm. Recent models write uniform sentences of 8 to 20 words held together by commas and full stops, so over-scrubbed text can read as more machine-made, not less. The skill keeps sentence length varied and lets ordinary punctuation back in.
6. Returns the revised text, a short list of what changed, and questions about anything only the author can supply.

## Example

From one of the test cases, an About page for a coffee roastery. The opening before:

> Nestled in the heart of Portland, Brightleaf Coffee Roasters stands as a testament to the enduring power of community and craft. Founded in 2014 by Maya Chen and Luis Ortega, Brightleaf has played a pivotal role in shaping the city's vibrant specialty coffee landscape.

After:

> Brightleaf Coffee Roasters is a coffee roastery in Portland. Maya Chen and Luis Ortega started it in 2014.

The original also claimed "recognition from local and national media outlets". The skill left that line out and asked which outlets, and when, because one named mention says more than an unnamed claim.

## Install

### Any agent, with the skills CLI

```bash
npx skills add Tahasinur/ai-tells-editor-skill
```

This installs the skill into Claude Code and other agents that support Agent Skills. The skill is listed on [skills.sh](https://skills.sh/Tahasinur/ai-tells-editor-skill).

### Claude (web, desktop and mobile apps)

1. Download [`ai-tells-editor.zip`](https://github.com/Tahasinur/ai-tells-editor-skill/raw/main/dist/ai-tells-editor.zip) from the `dist` folder.
2. In Claude, open **Customize > Skills**, click **+**, choose **Create skill**, then **Upload a skill**.
3. Upload the ZIP.

Skills need code execution turned on. Anthropic's help article [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) has the current steps for each plan.

### Claude Code

```bash
git clone https://github.com/Tahasinur/ai-tells-editor-skill.git
cp -r ai-tells-editor-skill/skills/ai-tells-editor ~/.claude/skills/
```

To use it in one project only, copy the folder into that project's `.claude/skills/` instead.

### Building the ZIP yourself

```bash
cd skills
zip -r ../dist/ai-tells-editor.zip ai-tells-editor -x 'ai-tells-editor/evals/*'
```

Claude expects the `ai-tells-editor/` folder at the top level of the ZIP, with `SKILL.md` inside it.

## Using it

Ask in your own words; Claude loads the skill when the request fits. For example:

- "Make our About page sound less like ChatGPT wrote it. Keep all the facts."
- "Clean up this Wikipedia draft so it doesn't read like an AI wrote it."
- "Does this cover letter sound like AI? Just tell me what gives it away."

The last kind of request gets a short report and no rewrite.

## The scanner on its own

`scripts/scan_tells.py` works without Claude. It needs Python 3.8 or later and nothing outside the standard library.

```bash
python skills/ai-tells-editor/scripts/scan_tells.py draft.txt --medium plain
python skills/ai-tells-editor/scripts/scan_tells.py article.wiki --medium wiki
cat post.md | python skills/ai-tells-editor/scripts/scan_tells.py - --medium markdown --json
```

`--medium` tells it where the text will live, which changes what counts as a problem: Markdown is fine in a README and wrong in wikitext. The report sorts hits into five tiers, from artifacts that should always go down to weak signals, and gives line numbers, density per 1,000 words, punctuation counts and the spread of sentence lengths.

Treat the counts as a map, not a score. Plenty of single hits are innocent ("rather than" is ordinary English); clusters are what matter.

## What's in the repository

```
skills/ai-tells-editor/
├── SKILL.md                      the workflow Claude follows
├── references/signs-catalog.md   every sign: watch-words, cause, fix, a before/after example
├── scripts/scan_tells.py         the pattern scanner
└── evals/                        three test cases with 17 checks
dist/ai-tells-editor.zip          the skill packaged for upload to Claude
LICENSE                           MIT, for everything except the catalogue
LICENSE-CATALOG.md                CC BY-SA 4.0 terms and attribution for the catalogue
```

## Tests

The three test cases cover a company About page, a Wikipedia draft full of ChatGPT leftovers, and a personal blog intro. With Claude Code v2.1.269 or later, run them from inside the skill folder:

```bash
cd skills/ai-tells-editor
claude plugin eval . --allow-tools Write,Edit,Bash --scaffold
```

These are real model runs and are billed as such.

## Limits

- No edit guarantees a particular result from AI detectors, whose error rates are high in both directions. The skill writes for human readers.
- Where a school, a journal or Wikipedia expects AI assistance to be disclosed, editing the text doesn't change that.
- On Wikipedia the real problems are verifiability and original synthesis. A draft that reads well but whose sources don't support it will still fail review, and the skill says so when the destination is Wikipedia.
- The catalogue reflects the Wikipedia page as of December 2026. The tells have changed roughly once a year as models change, so the word lists will date.

## Credits and license

The catalogue of signs is adapted from [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) and its [Style](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Style) and [Markup](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Markup) subpages, written by Wikipedia contributors and published under CC BY-SA 4.0.

- `skills/ai-tells-editor/references/signs-catalog.md` is licensed under CC BY-SA 4.0. See [LICENSE-CATALOG.md](LICENSE-CATALOG.md).
- Everything else is under the MIT License. See [LICENSE](LICENSE).
