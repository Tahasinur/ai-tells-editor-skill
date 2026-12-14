# Catalogue of AI writing signs

Distilled from Wikipedia:Signs of AI writing and its Style and Markup subpages (as of December 2026), by Wikipedia contributors. This file is an adaptation licensed under CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/); see LICENSE-CATALOG.md in the ai-tells-editor-skill repository. The before/after examples are invented for illustration. Where an "after" adds a fact, the fact comes from the source notes stated with the example: never add facts the author did not supply.

## Contents

1. Why the signs exist
2. Content families
3. Language families
4. AI vocabulary by era
5. Style and layout
6. Artifacts: chat leakage, placeholders, leaked codes
7. Punctuation and rhythm
8. Wikipedia-specific checks
9. Signs of human writing worth keeping
10. Indicators that don't work

---

## 1. Why the signs exist

| Cause | What it produces | Weight of one instance |
| --- | --- | --- |
| Smoothing toward the statistical middle | Legacy claims, "-ing" commentary, vague association, weasel words, triplets, AI vocabulary, Challenges sections | Low; clusters matter |
| Tuning for agreeable, careful prose | Hedges, "it is important to note", positive skew, "serves as", clerk voice, reassuring summaries | Low; clusters matter |
| Context collapse (chat leaks into the deliverable) | Notes to the user, HTML comments, placeholders, guideline jargon in prose | High |
| Format mismatch (chat apps speak Markdown) | \*\*bold\*\*, ## headings, code fences, leaked citation codes, emoji, curly quotes | High for codes and fences; low for quotes |
| Retrieval and fabrication | Invented or mismatched sources, talk about records and coverage | High once checked |
| Vendor countermeasures | Tells fade and new ones appear (em dashes dropped, punctuation flattened) | Changes yearly |

The practical rule: artifacts can be removed mechanically; tendencies need judgment, and you fix them by making the text more specific, not by swapping words.

---

## 2. Content families

### Significance, legacy and broader trends

Watch-words: stands/serves as, is a testament/reminder, pivotal/crucial/vital/key role, underscores/highlights its importance, reflects broader, symbolizing its enduring/lasting, setting the stage for, marking a shift, key turning point, evolving landscape, focal point, indelible mark, deeply rooted, forms part of the wider.

Why: models replace rare specifics with common, flattering framing. The subject ends up both vaguer and more exaggerated.

Fix: delete test. Replace with the specific fact, or cut.

- Before: "The Old Mill Bridge stands as a testament to the town's enduring commitment to connectivity, playing a pivotal role in shaping regional commerce."
- After (source notes: built 1931; only road link to the county town until the 1974 bypass): "The Old Mill Bridge was built in 1931 and was the town's only road link to the county town until the bypass opened in 1974."

Variants: biology text that stretches to ecosystem roles and conservation with no assessment behind it; a concession that the subject is minor followed by an argument for its importance; since mid-2026, the claim tucked inside a hedge ("though the figure should not be treated as exact, it indicates...").

### Commentary on an "-ing" clause

Watch-words: ", highlighting...", ", underscoring...", ", emphasizing...", ", reflecting...", ", symbolizing...", ", ensuring...", ", fostering...", ", contributing to...", ", showcasing...". Also "valuable insights", "resonates with".

Why: the participle tail is where unsourced interpretation goes. Models with web search may pin it on a named critic who never said it.

Fix: cut the tail, or turn it into a sourced, attributed sentence.

- Before: "The album reached number 12 in Canada, highlighting the band's growing international appeal."
- After: "The album reached number 12 in Canada."

### Invented discourse

Watch-words: has shaped conversations/discussions/debate about, sparked debate, prompted broader reflection, raising questions about. Often followed by a list of three abstract nouns.

Fix: ask who debated, and where. Name them from the sources or cut.

- Before: "The app has sparked debate about privacy, consent, and the ethics of data collection."
- After (source notes: consumer council complaint, March 2024): "In March 2024 the national consumer council filed a complaint about the app's sharing of location data."

### Coverage, notability and records

Watch-words: independent coverage, local/regional/national media outlets, trade publications, featured/profiled in, extensively documented, garnered recognition; records/databases/listings/filings identify or list, was identified as, is listed in, their professional profile lists.

Why: the model has absorbed notability rules and argues the case inside the text, or narrates its reading of a record.

Fix: state the fact and cite the source at the fact. Name an outlet only when what it said matters.

- Before: "Her work has been extensively covered by national and regional media outlets."
- After (source notes: Harbour Gazette review, 2019): "The Harbour Gazette reviewed her first collection in 2019."
- Before: "University records identify him as having served as dean from 2004 to 2011."
- After: "He was dean from 2004 to 2011."

### Online presence and low profile

Watch-words: maintains an active/strong digital or social media presence; maintains a low profile; keeps personal details private.

Fix: cut. If the platform matters (a YouTube channel that is the subject's main work), say what is there: "Her channel has posted weekly repair videos since 2019."

### Vague connection or association

Watch-words: associated with, connected with/to, in connection with, in association with, affiliated with.

Why: the model could not confirm the relation, so it asserts a fuzzy link.

Fix: state the actual relation if known; otherwise ask the author.

- Before: "She was associated with the Lyon Opera for several years."
- After (source notes: chorus member 1998 to 2003): "She sang in the Lyon Opera chorus from 1998 to 2003."

### Weasel attributions and inflated consensus

Watch-words: experts argue, observers have cited, some critics argue, industry reports, several sources (when one is cited), widely regarded, "such as" before a list that is in fact complete.

Fix: count plurals against sources. Name the source or narrow the claim.

- Before: "Critics have widely praised the film's cinematography."
- After (one review cited): "A review in the Harbour Gazette praised the cinematography."

### The formula ending

Watch-words: Despite its..., X faces several challenges; Despite these challenges; Challenges and legacy; Future outlook; In summary; In conclusion; Overall; the future looks bright. Also "Awards and recognition" headings and other "X and Y" headings.

Fix: cut the formula. Keep a specific, sourced difficulty if there is one, in its place in the narrative.

- Before: "Despite its success, the festival faces several challenges, including funding and rising costs. However, with continued community support, its future looks bright."
- After (source notes: 2023 deficit of 40,000 euros after sponsor withdrew): "The 2023 festival ran a deficit of 40,000 euros after its main sponsor withdrew."

### Disclaimers about sources and missing information

Three generations:

- 2023 to 2024: didactic notes. "It is important to note", safety advice, "rules vary by jurisdiction".
- 2024 to 2025: gap announcements. "Not publicly available", "not found in search results", followed by guesses about what the missing detail "likely" is.
- Mid-2026 on: corrective framing. "Should be treated as an estimate rather than a verified count", "does not by itself establish", "should not be confused with". Almost unheard of before July 2026.

Fix: say what the source says, in its own terms, or leave it out. A caveat stays only where a reader needs it, once, concretely.

- Before: "The figure of 10,000 attendees should be treated as an estimate rather than a verified count."
- After: "Organisers estimated attendance at 10,000."

---

## 3. Language families

### Avoiding "is" and "has"

Watch-words: serves as, stands as, functions as, acts as, marks, represents; boasts, features, offers (for "has"); holds the distinction of being; ventured into X as (for "was"); refers to (in a definition).

- Before: "The museum serves as the region's main archive and boasts a collection of 4,000 maps."
- After: "The museum is the region's main archive and has 4,000 maps."

### Negative parallelisms

Forms: "not only X but also Y"; "it's not just X, it's Y"; "not X, but Y"; "no X, no Y, just Z"; "Y rather than X" (common since 2026); and the cross-sentence version ("...a famous family. His life, however, took a different path").

Fix: keep a contrast only if a reader might really believe X. Otherwise state Y.

- Before: "It's not just a café, it's a community hub."
- After (source notes: weekly chess club, Sunday market): "The café hosts a weekly chess club and a Sunday market."

### Rule of three

Adjective triplets and phrase triplets that make thin analysis look complete. Stronger in edit summaries and short notes, where people rarely bother.

- Before: "The programme is innovative, inclusive, and impactful."
- After (source notes: trains 40 apprentices a year): "The programme trains 40 apprentices a year."

### "Refers to" leads for titles that are not names

- Before: "Rail transport in Ruritania refers to the network of railways operating in Ruritania."
- After: "Ruritania has about 1,200 km of railway, most of it single-track." (using the author's figures)

### Sentence-opening transitions

"Additionally,", "Furthermore,", "Moreover,", "Notably,", "Consequently," at the start of sentence after sentence. Only a few transitions are overused; one or two are normal.

---

## 4. AI vocabulary by era

Use the list literally: synonyms of these words are not tells, and context matters ("underscore" can mean an underline or a film score). Density is the signal.

| Period (model the guide links it to) | Overused words |
| --- | --- |
| 2023 to mid-2024 (GPT-4) | Additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate/intricacies, interplay, key, landscape, meticulously, pivotal, underscore, tapestry, testament, valuable, vibrant |
| Mid-2024 to mid-2025 (GPT-4o) | align with, bolstered, crucial, emphasizing, enhance, enduring, fostering, highlighting, pivotal, showcasing, underscore, vibrant |
| Mid-2025 to mid-2026 (GPT-5) | emphasizing, enhance, highlighting, showcasing, plus coverage vocabulary (independent coverage, media outlets, profiled in) |
| Mid-2026 on (GPT-6; thinly sourced) | challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritize, quietly, steady, universally; shorter sentences of about 8 to 20 words with mostly commas and full stops |
| Grok, any period | causal, empirical, correlate; still "underscore" |
| Promotional register (2023 to 2025) | nestled, in the heart of, boasts a, vibrant, rich, profound, showcasing, exemplifies, commitment to, natural beauty, groundbreaking, renowned, diverse array |

The trend: 2023 words were ornate and easy to spot; 2026 words are ordinary. For newer text, density and rhythm matter more than any single word.

---

## 5. Style and layout

| Sign | Fix |
| --- | --- |
| Title Case Headings | Sentence case, unless house style says otherwise |
| Bold on every key phrase, "key takeaways" style | Bold only real emphasis, or none |
| "• **Label:** sentence" lists | Prose, or a plain list of parallel items |
| Heading errors: title repeated as a heading, sections starting at level 3, level 1 headings, headings with nothing under them but more headings | Follow the medium's heading levels |
| Emoji as bullets or heading decoration | Remove, unless a social post wants them |
| Small bare tables ("Key statistics", "Name / Designation") | Prose or an infobox |
| Curly quotes mixed with straight ones | One style; straight in wikitext and code |

Curly quotes alone prove nothing: Word, macOS, iOS and citation tools produce them, and Gemini and Claude rarely do.

---

## 6. Artifacts

### Chat leakage

"Certainly!", "Of course!", "You're absolutely right!", "I hope this helps", "Would you like me to...", "let me know", "Here is a Wikipedia-style article", "more detailed breakdown", "[check/verify] ... before publishing", "Editor note", "after the draft is accepted", "once confirmed". In HTML comments these can run to whole sections of drafting instructions. Remove all of it.

### Placeholders

[Entertainer's Name], [Year], [Founder Names], (Add your channel URL here), "Evidence to be supplied: [...]", access-date=2025-XX-XX, INSERT_SOURCE_URL_##, example.com/source1, example.com/article, "Example Source Title", infobox comments like "Add if available with citation" (but check whether the template's own boilerplate includes such a comment).

### Leaked codes by chatbot

| Chatbot | Residue |
| --- | --- |
| ChatGPT | :contentReference[oaicite:0]{index=0}; [oai_citation:0‡site](url); source names with counters ("Wikipedia+1"); citeturn0search0 in private-use characters; turn0image0; {"attribution":{"attributableIndex":"1009-1"}}; utm_source=chatgpt.com or utm_source=openai; whole articles wrapped in nowiki tags after pasting into VisualEditor |
| Gemini | [cite: 17]; [span_1](start_span) ... (end_span); text wrapped in mark tags |
| Grok | grok-card tags; grok_render_citation_card_json; referrer=grok.com |
| DeepSeek | 【85†L261-269】 |
| Perplexity | [attached_file:1], [web:1]; ppl-ai-file-upload links |
| Copilot | utm_source=copilot.com |
| Unattributed (since June 2026) | :::writing{variant="document" id="12345"}, also "standard" and "chat_message" variants, sometimes translated |
| Various | ↩ back-link arrows by footnotes |

A tracking parameter shows a chatbot handled the URL, not necessarily that it wrote the prose.

---

## 7. Punctuation and rhythm

- Em dashes: older output (2022 to September 2026) used many, often spaced, in places where people use commas, parentheses or colons, for a sales-like punch. Reduce these; keep one where a person would use it.
- Since September 2026 the newest models are reported to avoid em dashes entirely and to lean on commas and full stops more than people do, with sentences held to about 8 to 20 words. Over-scrubbed text shows the same flatness. Vary length; let colons, semicolons and parentheses back in where they fit.
- Elegant variation: older models avoided repeating a word at all costs. Repeating the right word is fine. (Many non-native writers are taught to avoid repetition, so this is weak evidence about authorship.)

---

## 8. Wikipedia-specific checks

When the destination is Wikipedia, the problems that matter are verifiability, original synthesis and neutrality. Style is secondary.

Wikitext:
- Bold is '''text''', italics ''text'', headings == Heading == starting at level 2, external links [url text], internal links [[Page]].
- No level 1 headings, no repeated title heading at the top, no Markdown code fences, no horizontal rules between sections.
- Categories must exist; "Category people" (colon and word lost on copy) is a strong tell. {{DEFAULTSORT:Surname, Firstname}} needs its colon.
- Don't invent templates or infobox parameters; check the template exists.
- No pre-placed maintenance or AfC templates, especially {{AfC submission|d}}, which declines the draft.
- No "submission statement" or reviewer note in the draft arguing that it meets notability guidelines.

Citations:
- Every reference must be real and must support the sentence it's attached to. Open each one.
- Dead links that were never archived, ISBNs that fail their checksum, DOIs that resolve to unrelated papers, and book citations without page numbers are red flags.
- Don't cite a famous general book for a specific claim unless the cited page says it.
- Remove tracking parameters from URLs.
- If a citation is a placeholder, leave the claim out or mark it {{citation needed}}; never invent a source.

Lead and body:
- The lead says what the subject is ("X is a Norwegian folk band...").
- Attribute opinions to named sources; no "critics have praised" without the critics.
- No legacy, influence or "shaped discussions" claims unless a reliable source makes them.

Edit summaries (if the user asks for one):
- Short, specific, in the community's shorthand: "ce", "add source for 2017 release date", "trim unsourced claims".
- Avoid the AI formulas: assurances of compliance ("for neutrality and clarity per Wikipedia guidelines"), lists of what was preserved, parameter-name inventories, "addressed reviewer feedback".

Disclosure: Wikipedia expects editors to take responsibility for LLM-assisted text and has specific rules about it. Editing a draft so it reads well doesn't change those rules; the user should follow them.

---

## 9. Signs of human writing worth keeping

Over 25 years of Wikipedia text, these appear more in human writing than in AI output. Don't edit them away:

- Plain "is/has" phrases: "there is a", "it has a".
- Plain verbs: wrote, moved, used, tried, died.
- Superlatives and definite claims, when sourced: "one of the best", "is the only", "was the first".
- Qualifiers and intensifiers: "very", "perhaps", "tends to".
- Occasional wordy constructions: "as a result of", "in order to", "the fact that".
- Specific, odd, unglamorous details.

---

## 10. Indicators that don't work

Don't "fix" these; they are not evidence of AI writing:

- Perfect grammar.
- A mix of casual and formal registers.
- "Bland" or "robotic" prose in general (AI text is positive and verbose rather than robotic).
- Formal, academic or "fancy" prose in general (the link is to specific words only).
- Transition words on their own.
- Unsourced content (most uncited Wikipedia articles predate chatbots).
- Bizarre or correct wikitext (browser extensions, VisualEditor bugs and the Preview button explain most of it).
- A high score from an AI detector (their error rates are significant in both directions).
