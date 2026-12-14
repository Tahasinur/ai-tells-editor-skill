---
name: ai-tells-editor
description: Edit AI-drafted text so it reads like careful human writing, using the catalogue of AI tells from Wikipedia's "Signs of AI writing" (puffed-up significance, "-ing" commentary, vague "associated with" links, source hedging, AI vocabulary, "not just X but Y", the rule of three, chatbot leftovers, Markdown and citation residue, flattened rhythm). Use it whenever someone asks to make a draft sound less like AI or ChatGPT, less robotic, generic or corporate, to "de-AI" or "humanize" it, or to check writing for AI tells, whether it is an essay, blog post, bio, About page, email, report, Wikipedia draft or edit summary, even if they only say it "sounds off" or "sounds like a bot".
---

# AI tells editor

The goal is text that a careful reader would not take for chatbot output because it has become better writing: specific, plainly phrased, honest about what it knows, with a natural rhythm. It is not a disguise.

That framing matters because of where the tells come from. Wikipedia's field guide traces them to a handful of causes: models smooth rare, specific facts into common, generic praise; preference tuning makes them hedge and reassure; the chat with the user leaks into the deliverable; chat apps speak Markdown; and models with search attach claims to sources that never made them. Each tell is a symptom of one of those. Swapping "delve" for "dig into" leaves the empty sentence in place and only hides the evidence, which the guide explicitly warns against. So fix what the tell points to.

## Before you start

Work out three things, from the request or the text itself:

- **Destination and genre.** A Wikipedia article, a company website, a personal blog, an academic paper and an email each have different norms. Markdown is right in a README and wrong in wikitext; emoji are fine in a social post and odd in a report. Judge against the destination, not a generic idea of "human".
- **How heavy an edit.** Default to preserving the meaning, structure and voice, and changing what reads as machine-made or says nothing. Do a full rewrite only if asked.
- **What facts you actually have.** Everything in the original, anything the user adds, and any sources they point to. Nothing else.

If the destination is unclear, pick the most likely one and say which you assumed.

## Workflow

### 1. Scan

For anything longer than about 150 words, or any file, run the scanner:

```bash
python scripts/scan_tells.py draft.txt --medium plain      # or markdown / wiki
cat draft.txt | python scripts/scan_tells.py - --medium wiki
```

It groups hits by family and tier, gives a density per 1,000 words, shows line numbers, and reports punctuation and sentence-length spread. Use it as a map of where to look. Plenty of single hits are innocent ("rather than" and "crucial" are ordinary English), so look for clusters. For short text, read it against the families below instead.

### 2. Remove artifacts

These are almost never produced by a person writing directly, so remove or convert every one:

- Messages to the chatbot user: "Certainly!", "I hope this helps", "Would you like me to...", "Here is a Wikipedia-style...", "verify before publishing", instruction notes in HTML comments.
- Placeholders: [Name], [Year], (Add your URL here), 2025-XX-XX, example.com/source1, INSERT_SOURCE_URL, "Example Source Title".
- Leaked citation and interface codes: contentReference[oaicite:0], oai_citation, turn0search0, [cite: 3], [span_1](start_span), grok-card, 【12†L3-5】, [attached_file:1], :::writing{...}, the ↩ arrow, utm_source=chatgpt.com on URLs.
- "As an AI language model", knowledge-cutoff notes, refusals.
- Markdown in a medium that does not render it: \*\*bold\*\*, ## headings, code fences, \[text\](url).

When a removed placeholder or code leaves a gap, do not fill it with an invented fact or source. Write around the gap and list it for the user (see Output).

### 3. Fix the content

This step matters most and is where most of the improvement comes from. For every sentence that interprets rather than reports, run three tests:

- **Delete test.** Remove the sentence. If no fact is lost, it was commentary. Cut it, or replace it with the fact it was gesturing at.
- **Source test.** If it claims importance, influence, consensus, reception or coverage, is that claim in the text's sources or the user's material? If not, cut it or list it as needing a source.
- **Swap test.** Could the sentence describe a different subject without changes? Then it says nothing about this one.

The families these tests catch (watch-words and before/after examples are in `references/signs-catalog.md`):

- Significance and legacy: "stands as a testament to", "played a pivotal role in shaping", "reflects broader trends", "left an indelible mark".
- Commentary hung on an "-ing" clause: ", highlighting its...", ", underscoring...", ", reflecting...", ", ensuring...".
- Invented discourse: "has sparked debate about X, Y and Z", "shaped conversations around".
- Talk about coverage or records instead of the subject: "featured in national and regional media outlets", "records identify her as".
- Vague relations: "associated with", "connected to", "in connection with". State the real relation (founded, taught at, played in) if the text or user gives it; otherwise flag it.
- Weasel attributions: "experts argue", "critics have widely praised", plurals resting on one source.
- Filler for thin subjects: "maintains an active social media presence", "keeps a low profile".
- The formula ending: "Despite its success, X faces challenges...", "Future outlook", "In conclusion", a paragraph that restates the piece.
- Disclaimers about sources: "should be treated as an estimate rather than...", "based on available information", "details remain limited". State what the source says ("Organisers estimated attendance at 10,000") or leave it out.

Replace with the specific thing the vague phrase stood in for: a number, a name, a date, an example, a quotation the user supplied. Specificity is the strongest single marker of human writing. When the specific fact is not available, a short plain sentence beats an inflated one, and sometimes no sentence beats both.

### 4. Fix the language

- Use "is", "are" and "has". Replace "serves as", "stands as", "boasts", "features", "holds the distinction of being". Define the thing, not the term: "X is...", not "X refers to...", unless the piece really is about a word.
- Undo contrasts that answer a doubt nobody raised: "not just X, but Y", "it's not X, it's Y", "Y rather than X", "no X, no Y, just Z". Keep one only where a reader might really believe X.
- Break automatic triplets. If the honest list has two items or four, use two or four.
- Thin out AI vocabulary where it clusters: delve, tapestry, testament, pivotal, crucial, intricate, interplay, vibrant, showcase, underscore, foster, enhance, garner, bolster, landscape (as an abstract noun), meticulous, seamless, robust, realm, "align with", "in today's fast-paced world". Use the plain word or cut the clause. Don't hunt for synonyms of these words; the synonyms are not tells, and a swap keeps the emptiness.
- Prefer plain verbs: wrote (not authored), used (not utilized), died (not passed away), moved (not relocated), tried (not attempted).
- Drop sentence-opening "Additionally,", "Furthermore,", "Moreover,", "Notably," when they only mark sequence.

### 5. Fix style and layout for the destination

- Sentence case for headings, unless the destination's house style uses title case.
- Bold only for real emphasis or where the format expects it, not for every key phrase.
- Turn "• **Label:** sentence" lists into prose when the content reads as prose. Keep lists for genuinely parallel items.
- No emoji as bullets or heading decorations, unless it's a social post and the user wants them.
- Quotation marks and apostrophes consistent with the medium (straight in wikitext and code).
- Reduce mechanical em dashes, especially spaced ones used for punch. Don't ban them.

### 6. Restore a human rhythm and don't overcorrect

Newer models avoid em dashes completely and write uniform sentences of 8 to 20 words held together by commas and full stops. That flatness is now a tell of its own, so an over-scrubbed text can read as more machine-made, not less. After the edits:

- Vary sentence length. Some short. Some longer, with a subordinate clause that carries a real qualification.
- Let ordinary punctuation back in where it fits: a colon, a parenthesis, a semicolon, the occasional dash.
- Keep honest qualifiers ("probably", "tends to", "perhaps") and plain definite claims ("was the first", "is the only") where the facts support them. People use both; models tend to avoid both.
- A few plain, slightly wordy phrases ("in order to", "the fact that") are fine. Don't sand every sentence to the same finish.
- Keep the author's own quirks: dialect, non-native phrasing, house style, jokes.

### 7. Re-scan and check the meaning

Run the scanner on the result and check that the clusters are gone. Don't chase zero, and never contort a sentence to dodge a pattern. Then compare against the original, item by item: every fact, number, name, date, quotation and citation should still be there unless you cut it deliberately as unsupported (and listed it). Make sure you added no facts, sources, quotes or numbers of your own.

## Output

Return, in this order:

1. **The revised text**, in the same format and medium as the input. Pasted text goes back in your reply. For a file, write a new file beside the original with `-edited` added to the name; don't overwrite the original.
2. **What changed**: three to six short bullets by family ("cut four legacy and significance claims", "replaced 'serves as' constructions with 'is'"). Not a line-by-line log.
3. **Needs your input**: each place where a vague phrase stood in for a fact you don't have, phrased as a question the author can answer. For example: "'recognition from national media outlets': which outlets, and when?" or "'associated with the orchestra': what was his role?" If the user wants a draft they will keep working on, you can also leave a visible marker in the text, such as [which outlets?].

The text is the deliverable, so keep the notes brief.

If the user only asks for a check ("does this sound like AI?", "what gives it away?"), don't rewrite. Run the scanner, then report the clusters that matter most, each with one or two quoted examples and the line, and the three to five changes that would help most. Say plainly that a check like this can't establish who or what wrote a text; it can only show which patterns are present.

## Leave these alone

Wikipedia's guide lists indicators that people use but that don't work. Changing them does not make text read as more human and can make it worse:

- Perfect grammar, a formal or academic register, or a mix of casual and formal tone.
- An occasional transition word.
- Correct formatting.
- An absence of citations in genres that don't cite.

## Limits to mention when they matter

- No edit guarantees a particular result from AI detectors. Their error rates are high in both directions, so aim the text at human readers.
- Where a venue expects AI assistance to be disclosed (many journals and schools, and Wikipedia), editing the text doesn't change that.
- On Wikipedia the real problems are verifiability and original synthesis. A draft that sounds human but whose sources don't support it still fails review. For Wikipedia drafts, read the Wikipedia section of `references/signs-catalog.md`: it covers wikitext, citation checks, edit summaries and AfC submissions.

## Reference

`references/signs-catalog.md` holds the full catalogue: each family with watch-words, the cause, the fix and a before/after example; AI vocabulary by model era; leaked-code formats by chatbot; Wikipedia-specific checks; and signs of human writing worth keeping. Read the section for a family the scanner flags heavily, or the Wikipedia section when the destination is Wikipedia.
