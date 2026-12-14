#!/usr/bin/env python3
"""Scan text for AI-writing tells, grouped by family and tier.

Based on the catalogue in Wikipedia:Signs of AI writing (December 2026).
The report is a map of where to look, not a score to drive to zero:
many single hits are innocent. Clusters are what matter.

Usage:
    python scan_tells.py FILE [--medium plain|markdown|wiki] [--json] [--examples N]
    cat draft.txt | python scan_tells.py - --medium wiki
"""

import argparse
import bisect
import json
import re
import statistics
import sys

I = re.I
M = re.M

# (id, label, tier, patterns, flags). Tier 1 = artifacts (remove all),
# 2 = content, 3 = language, 4 = style/layout, 5 = weak/background signal.
FAMILIES = [
    # ---- Tier 1: artifacts -------------------------------------------------
    ("leaked_codes", "Leaked chatbot citation or UI codes", 1, [
        r"contentReference\[", r"oaicite", r"oai_citation",
        r"turn\d+(?:search|image|news|file)\d+", r"\[cite:\s*\d",
        r"\[span_\d+\]\((?:start|end)_span\)", r"grok[-_](?:card|render)",
        r"【\d+†", r"\[(?:attached_file|web):\d+\]", r"ppl-ai-file-upload",
        r":::writing", r"utm_source=(?:chatgpt\.com|openai|copilot\.com)",
        r"referrer=grok\.com", r"attributableIndex", r"↩", r"[-]",
    ], 0),
    ("chat_leakage", "Words addressed to the chatbot user", 1, [
        r"\b(?:certainly|of course|absolutely|great question)!",
        r"\bI hope (?:this|that) helps\b", r"\byou'?re absolutely right\b",
        r"\bwould you like (?:me )?to\b", r"\blet me know\b", r"\bfeel free to\b",
        r"\bis there anything else\b",
        r"\bhere(?:'s| is) (?:a|an|the|your) (?:\w+[- ])?(?:revised|rewritten|polished|draft|version|wikipedia|summary|article|breakdown|paraphrase)",
        r"\bas an AI\b", r"\b(?:large )?language model\b",
        r"\bmy (?:last )?(?:knowledge|training) (?:update|cutoff|cut-off)\b",
        r"\b(?:verify|check|confirm)\b[^.\n]{0,40}\bbefore (?:publishing|publication|submitting|submission|posting)\b",
        r"\beditor'?s? note\b", r"\bsubmission note\b", r"\breviewer note\b", r"<!--",
        r"\bwikipedia-style\b",
    ], I),
    ("placeholders", "Unfilled placeholders and template blanks", 1, [
        r"\[(?:insert|add|your|name|year|date|company|founder|url|link|source|citation|location|title|number|entertainer)[^\]\n]{0,40}\]",
        r"\((?:add|insert)\b[^)\n]{0,40}\)", r"\b20\d\d-(?:xx|XX)-(?:xx|XX)\b",
        r"\bINSERT_[A-Z_]+", r"\bexample\.com/\S+", r"\bExample Source Title\b",
        r"\blorem ipsum\b",
    ], 0),
    # ---- Tier 2: content ---------------------------------------------------
    ("significance", "Puffed-up significance, legacy, broader trends", 2, [
        r"\b(?:stands?|serves?|stood|served) as (?:a |an )?(?:enduring |lasting |powerful )?(?:testament|reminder|symbol|beacon)\b",
        r"\ba testament to\b",
        r"\b(?:pivotal|crucial|vital|key|significant|central|instrumental) role\b",
        r"\b(?:underscor|highlight|emphasi[sz])\w* (?:its|the|their|his|her) (?:importance|significance|role|commitment|relevance)\b",
        r"\breflect\w* (?:a |the )?(?:broader|wider|growing)\b",
        r"\b(?:enduring|lasting|indelible|ongoing|profound) (?:legacy|mark|impact|influence|significance)\b",
        r"\bset(?:s|ting)? the stage\b", r"\b(?:evolving|changing|shifting|dynamic) landscape\b",
        r"\bdeeply rooted\b", r"\bfocal point\b", r"\bturning point\b",
        r"\bforms? part of (?:the |a )?(?:wider|broader)\b",
        r"\bbroader (?:trends?|context|significance|movement|history)\b",
        r"\bcontribut\w* to the (?:broader|wider|rich|growing)\b",
        r"\brich (?:cultural )?(?:heritage|tapestry|history|tradition)\b",
        r"\bshap(?:e|es|ed|ing) the (?:future|landscape|course|direction)\b",
        r"\bmark(?:s|ed|ing)? (?:a|the) (?:shift|turning point|milestone|new era|departure)\b",
    ], I),
    ("ing_tails", "Commentary tacked on with an -ing clause", 2, [
        r",\s+(?:highlighting|underscoring|emphasi[sz]ing|reflecting|symboli[sz]ing|showcasing|ensuring|fostering|cementing|solidifying|demonstrating|illustrating|signall?ing|reinforcing|marking|contributing to|paving the way)\b",
    ], I),
    ("discourse", "Invented debates and discussions", 2, [
        r"\b(?:shap|spark|prompt|generat|fuel|ignit|stimulat)\w* (?:\w+ )?(?:debates?|discussions?|conversations?|discourse|reflection)\b",
        r"\bpublic discourse\b", r"\braising (?:important |profound )?questions about\b",
    ], I),
    ("coverage", "Talk about media coverage and notability", 2, [
        r"\bindependent coverage\b",
        r"\b(?:national|regional|local|international|mainstream|major) (?:media|news) (?:outlets|coverage|networks|publications)\b",
        r"\btrade publications\b",
        r"\b(?:featured|profiled|covered|cited) (?:in|by) (?:several|numerous|multiple|various|major|leading)\b",
        r"\bextensively (?:documented|covered|reported)\b",
        r"\bgarner\w* (?:significant |widespread |considerable )?(?:attention|recognition|acclaim|coverage)\b",
    ], I),
    ("records", "Narrating what records or databases 'identify'", 2, [
        r"\b(?:records|databases?|listings?|filings?|registr(?:y|ies)|profiles?|curriculum vitae|CV|materials)\s+(?:also\s+)?(?:identif(?:y|ies)|lists?|describes?|records?|indicates?)\b",
        r"\bis listed (?:in|on|as)\b", r"\bwas identified (?:by|as|in)\b",
    ], I),
    ("online_presence", "'Maintains an active online presence' filler", 2, [
        r"\b(?:active|strong|robust|growing|significant|vibrant)\s+(?:social media|digital|online)\s+presence\b",
        r"\bmaintains? (?:a|an) [^.\n]{0,20}presence\b",
    ], I),
    ("association", "Vague 'associated with' relations", 2, [
        r"\b(?:associated|connected|affiliated) (?:with|to)\b", r"\bin (?:connection|association) with\b",
    ], I),
    ("weasel", "Vague attributions and inflated consensus", 2, [
        r"\b(?:experts|observers|critics|analysts|scholars|commentators|researchers|historians)\s+(?:have\s+)?(?:argue|argued|note|noted|say|said|suggest|suggested|cite|cited|point(?:ed)? out|agree)\b",
        r"\b(?:some|many|several|numerous) (?:critics|scholars|observers|experts|commentators|sources|publications|reviewers)\b",
        r"\bindustry reports\b", r"\bwidely (?:regarded|considered|seen|viewed|praised|recogni[sz]ed|acclaimed)\b",
        r"\bdescribed in (?:scholarship|the literature)\b",
    ], I),
    ("formula_ending", "Challenges / future outlook / conclusion formula", 2, [
        r"\bdespite (?:its|these|their|the|his|her)\b[^.\n]{0,80}\b(?:challenges|setbacks|obstacles|difficulties)\b",
        r"\bfac(?:e|es|ed|ing) (?:several |many |numerous |significant |various |a number of )?challenges\b",
        r"\bfuture (?:outlook|prospects|directions)\b", r"\bin (?:summary|conclusion)\b",
        r"^\s*overall,", r"\b(?:future|outlook) (?:looks|remains) (?:bright|promising)\b",
        r"^\s*(?:#+\s*|=+\s*)?(?:challenges(?: and \w+)?|conclusion|future outlook|awards and recognition)\s*=*\s*$",
    ], I | M),
    ("source_hedging", "Disclaimers about sources and missing information", 2, [
        r"\bshould (?:not )?be (?:treated|read|understood|viewed|seen|presented|interpreted|taken) as\b",
        r"\bbased on (?:the )?(?:available|provided|limited) (?:information|sources|evidence|data)\b",
        r"\bdoes not (?:by itself |necessarily |alone )?(?:establish|prove|confirm|demonstrate)\b",
        r"\b(?:details|information|records|data) (?:are|is|remain|remains) (?:limited|scarce|sparse|unavailable)\b",
        r"\bnot (?:widely|publicly|readily) (?:available|documented|disclosed|known|reported)\b",
        r"\bin the (?:provided|available) (?:sources|text|materials|search results)\b",
        r"\b(?:it is|it's) (?:important|worth|crucial) (?:to note|noting|to remember)\b",
        r"\bshould not be confused with\b", r"\b(?:maintains|keeps) a low profile\b",
    ], I),
    # ---- Tier 3: language --------------------------------------------------
    ("copula", "Avoiding plain 'is/has' (serves as, boasts, refers to)", 3, [
        r"\b(?:serves|served|serving|stands|stood|functions|functioned|acts|acted|operates|operated) as (?:a|an|the|its|one)\b",
        r"\bholds the distinction\b", r"\bboast(?:s|ed|ing)?\b", r"\brefers to\b",
        r"\brepresents (?:a|an)\b",
    ], I),
    ("neg_parallel", "Negative parallelisms (not just X but Y; Y rather than X)", 3, [
        r"\bnot (?:only|just|merely|simply)\b[^.\n]{1,100}?\bbut(?: also)?\b",
        r"\b(?:is|was|are|were|it'?s|that'?s)\s+not\s+(?:just|merely|only|simply)\b",
        r"\b(?:isn'?t|wasn'?t|aren'?t)\s+(?:just|merely|only|simply)\b",
        r"\brather than\b", r"\bno [^,.\n]{1,30}, no [^,.\n]{1,30}, just\b",
        r"\bit'?s not [^,.\n]{1,40}, it'?s\b",
    ], I),
    ("ai_vocab", "AI vocabulary (2023-2025 eras)", 3, [
        r"\bdelv(?:e|es|ed|ing)\b", r"\btapestr(?:y|ies)\b", r"\btestament\b", r"\bpivotal\b",
        r"\bcrucial(?:ly)?\b", r"\bintricac(?:y|ies)\b", r"\bintricate(?:ly)?\b", r"\binterplay\b",
        r"\bvibrant\b", r"\bshowcas(?:e|es|ed|ing)\b", r"\bunderscor(?:e|es|ed|ing)\b",
        r"\bfoster(?:s|ed|ing)?\b", r"\benhanc(?:e|es|ed|ing|ement)\b", r"\bgarner(?:s|ed|ing)?\b",
        r"\bbolster(?:s|ed|ing)?\b", r"\benduring\b", r"\bmeticulous(?:ly)?\b", r"\blandscape\b",
        r"\brealm\b", r"\bseamless(?:ly)?\b", r"\brobust\b", r"\balign(?:s|ed)? with\b",
        r"\bdeep dive\b", r"^\s*additionally\b", r"\bvaluable\b", r"\bhighlight(?:s|ed|ing)?\b",
        r"\bemphasi[sz](?:e|es|ed|ing)\b", r"\bnestled\b", r"\bin the heart of\b",
        r"\bgroundbreaking\b", r"\brenowned\b", r"\bdiverse array\b", r"\bcommitment to\b",
        r"\bin today'?s (?:fast-paced|digital|modern|ever-changing|rapidly evolving|interconnected) (?:world|age|landscape|era|society)\b",
        r"\bunwavering\b", r"\bstepping stone\b", r"\bnavigat(?:e|es|ed|ing) the (?:complexities|challenges)\b",
        r"\bembark(?:s|ed|ing)? on\b",
    ], I | M),
    ("transitions", "Sentence-opening transitions", 3, [
        r"(?:^|[.!?]\s+)(?:Additionally|Furthermore|Moreover|Notably|Consequently|Importantly),",
    ], M),
    # ---- Tier 4: style and layout -----------------------------------------
    ("inline_header_list", "Bullet + bold label + colon lists", 4, [
        r"^\s*(?:[-*•–]|\d+\.)\s*\*\*[^*\n]+\*\*\s*:?",
        r"^\s*(?:[-*•–]|\d+\.)\s*'''[^'\n]+'''\s*:",
    ], M),
    ("emoji_bullets", "Emoji used as bullets or heading decoration", 4, [
        r"^\s*(?:[-*•]\s*)?(?:#+\s*)?[\U0001F300-\U0001FAFF☀-➿⭐✅]",
    ], M),
    ("bold", "Bold text", 4, [r"\*\*[^*\n]{1,80}\*\*", r"'''[^'\n]{1,80}'''"], 0),
    # ---- Tier 5: weak, density only ---------------------------------------
    ("vocab_2026", "2026 vocabulary list (weak; density only)", 5, [
        r"\bleverag(?:e|es|ed|ing)\b", r"\bmultifaceted\b", r"\bprioriti[sz](?:e|es|ed|ing)\b",
        r"\bdependabl[ey]\b", r"\bquietly\b", r"\bstead(?:y|ily)\b", r"\buniversally\b",
        r"\becho(?:ed|es|ing)\b", r"\bclearer\b", r"\bpractical\b", r"\bmatters\b",
        r"\bchalleng(?:e|es)\b",
    ], I),
    ("grok_vocab", "Grok-style quasi-scientific words (weak)", 5, [
        r"\bcausal(?:ly)?\b", r"\bempirical(?:ly)?\b", r"\bcorrelat(?:e|es|ed|ion|ions)\b",
    ], I),
    ("triads", "Lists of three (rule of three; weak)", 5, [
        r"\b\w+(?:\s\w+){0,2},\s\w+(?:\s\w+){0,2},?\s(?:and|or)\s\w+",
    ], 0),
]

MARKDOWN_IN_NON_MD = ("markdown_residue", "Markdown syntax in a medium that does not render it", 1, [
    r"^#{1,6}\s", r"^```", r"\[[^\]\n]{1,80}\]\(https?://", r"^\s*(?:---|\*\*\*|___)\s*$",
    r"\*\*[^*\n]{1,80}\*\*",
], M)

WIKI_ONLY = ("wikitext_errors", "Wikitext errors typical of chatbots", 1, [
    r"^=\s*[^=\n]+?\s*=\s*$",                 # level 1 heading
    r"\[\[Category [A-Za-z]",                 # 'Category people' breakage
    r"\{\{DEFAULTSORT,",                       # colon stripped on copy
    r"\{\{AfC submission\|d\b",                # self-declined AfC template
    r"<nowiki>",
], I | M)

TIER_NAMES = {
    1: "Tier 1 - artifacts (remove every one)",
    2: "Tier 2 - content (delete / source / swap tests)",
    3: "Tier 3 - language",
    4: "Tier 4 - style and layout",
    5: "Tier 5 - weak signals (meaningful only at high density)",
}

SMALL_WORDS = {"a", "an", "the", "and", "or", "but", "of", "in", "on", "at", "to", "for",
               "by", "with", "from", "as", "vs", "via", "into", "over", "per"}


def line_index(text):
    starts = [0]
    for m in re.finditer(r"\n", text):
        starts.append(m.end())
    return starts


def snippet(text, start, end, width=40):
    a = max(0, start - width)
    b = min(len(text), end + width)
    s = text[a:b].replace("\n", " ")
    return ("..." if a > 0 else "") + s.strip() + ("..." if b < len(text) else "")


def scan_family(text, starts, patterns, flags):
    hits = []
    spans = []
    for p in patterns:
        for m in re.finditer(p, text, flags):
            # Two patterns in one family can match the same phrase; count it once.
            if any(m.start() < b and a < m.end() for a, b in spans):
                continue
            spans.append((m.start(), m.end()))
            line = bisect.bisect_right(starts, m.start())
            hits.append((line, m.start(), m.end()))
    hits.sort()
    return hits


def prose_sentences(text):
    out = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or re.match(r"^(#|=|\||[-*•]\s|\d+\.\s|<|\{\{|\[\[Category)", line):
            continue
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z\"'“(])", line):
            words = re.findall(r"[\w'’-]+", s)
            if len(words) >= 3:
                out.append(len(words))
    return out


def title_case_headings(text):
    found = []
    for i, raw in enumerate(text.splitlines(), 1):
        m = re.match(r"^\s*(?:#{1,6}\s+|=+\s*)(.+?)\s*=*\s*$", raw)
        if not m:
            continue
        words = [w for w in re.findall(r"[A-Za-z][\w'-]*", m.group(1))]
        content = [w for w in words if w.lower() not in SMALL_WORDS]
        if len(words) >= 3 and len(content) >= 2:
            caps = sum(1 for w in content if w[0].isupper())
            if caps == len(content) and any(w[0].isupper() for w in words[1:]):
                found.append((i, m.group(1).strip()))
    return found


def analyse(text, medium, n_examples):
    starts = line_index(text)
    words = len(re.findall(r"[\w'’-]+", text))
    per_k = (lambda n: round(n * 1000 / words, 1)) if words else (lambda n: 0.0)

    families = list(FAMILIES)
    if medium != "markdown":
        families.insert(3, MARKDOWN_IN_NON_MD)
    if medium == "wiki":
        families.insert(3, WIKI_ONLY)

    results = []
    for fid, label, tier, patterns, flags in families:
        if fid == "bold" and medium != "markdown":
            continue  # already covered by markdown_residue for non-markdown media
        hits = scan_family(text, starts, patterns, flags)
        if not hits:
            continue
        results.append({
            "id": fid, "label": label, "tier": tier, "count": len(hits),
            "per_1000_words": per_k(len(hits)),
            "examples": [{"line": ln, "text": snippet(text, a, b)} for ln, a, b in hits[:n_examples]],
        })

    tc = title_case_headings(text)
    if tc:
        results.append({"id": "title_case_headings", "label": "Title Case headings", "tier": 4,
                        "count": len(tc), "per_1000_words": per_k(len(tc)),
                        "examples": [{"line": ln, "text": h} for ln, h in tc[:n_examples]]})

    punct = {
        "em_dash": text.count("—"),
        "spaced_em_dash": len(re.findall(r" — ", text)),
        "en_dash": text.count("–"),
        "semicolon": text.count(";"),
        "colon": len(re.findall(r":(?!//)", text)),
        "parentheses": text.count("("),
        "curly_quotes": len(re.findall(r"[“”‘’]", text)),
        "straight_quotes": len(re.findall(r"[\"']", text)),
    }

    lens = prose_sentences(text)
    rhythm = {}
    notes = []
    if lens:
        rhythm = {
            "sentences": len(lens),
            "mean_words": round(statistics.mean(lens), 1),
            "stdev_words": round(statistics.pstdev(lens), 1),
            "share_8_to_20_words": round(sum(1 for n in lens if 8 <= n <= 20) / len(lens), 2),
            "share_over_30_words": round(sum(1 for n in lens if n > 30) / len(lens), 2),
            "share_under_8_words": round(sum(1 for n in lens if n < 8) / len(lens), 2),
        }
        if len(lens) >= 8 and rhythm["share_8_to_20_words"] >= 0.8 and rhythm["stdev_words"] < 5:
            notes.append("Uniform rhythm: most sentences are 8-20 words with little variation "
                         "(a 2026-era tell). Vary length.")
    if words:
        if per_k(punct["em_dash"]) > 5:
            notes.append(f"High em dash density ({per_k(punct['em_dash'])} per 1,000 words). "
                         "Replace most with commas, colons or parentheses; keep the odd one.")
        if words > 300 and punct["em_dash"] == 0 and punct["semicolon"] == 0 \
                and punct["parentheses"] == 0 and punct["colon"] <= 1:
            notes.append("Flattened punctuation: no dashes, semicolons or parentheses in a long "
                         "text (a post-2026 tell). Let ordinary punctuation back in where it fits.")
        if punct["curly_quotes"] and punct["straight_quotes"] and medium != "wiki":
            notes.append("Curly and straight quotes are mixed. Pick one style.")
        if punct["curly_quotes"] and medium == "wiki":
            notes.append("Curly quotes in wikitext: use straight quotes.")

    clusters = [r["label"] for r in results
                if r["tier"] in (1, 2, 3) and (r["tier"] == 1 or r["count"] >= 3 or r["per_1000_words"] >= 4)]
    return {"words": words, "medium": medium, "families": results, "punctuation": punct,
            "rhythm": rhythm, "notes": notes, "clusters": clusters}


def print_report(rep):
    print(f"AI-tells scan  |  {rep['words']} words  |  medium: {rep['medium']}")
    print("Counts are a map, not a score. Look for clusters; single hits are often innocent.\n")
    if rep["clusters"]:
        print("Clusters to work on first: " + "; ".join(rep["clusters"]) + "\n")
    else:
        print("No clusters found.\n")
    for tier in range(1, 6):
        fams = [f for f in rep["families"] if f["tier"] == tier]
        if not fams:
            continue
        print(TIER_NAMES[tier])
        for f in fams:
            print(f"  {f['label']}: {f['count']}  ({f['per_1000_words']}/1k words)")
            if tier < 5:
                for ex in f["examples"]:
                    print(f"      L{ex['line']}: {ex['text']}")
        print()
    p = rep["punctuation"]
    print("Punctuation: " + ", ".join(f"{k.replace('_', ' ')} {v}" for k, v in p.items()))
    if rep["rhythm"]:
        r = rep["rhythm"]
        print(f"Sentences: {r['sentences']}, mean {r['mean_words']} words, sd {r['stdev_words']}, "
              f"{int(r['share_8_to_20_words'] * 100)}% in 8-20 words, "
              f"{int(r['share_over_30_words'] * 100)}% over 30, {int(r['share_under_8_words'] * 100)}% under 8")
    for n in rep["notes"]:
        print("Note: " + n)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("path", nargs="?", default="-", help="text file, or - for stdin")
    ap.add_argument("--medium", choices=["plain", "markdown", "wiki"], default="plain",
                    help="where the text will live: plain prose, Markdown, or wikitext")
    ap.add_argument("--json", action="store_true", help="print JSON instead of a report")
    ap.add_argument("--examples", type=int, default=3, help="examples shown per family")
    args = ap.parse_args()
    if args.path == "-":
        text = sys.stdin.read()
    else:
        with open(args.path, encoding="utf-8", errors="replace") as fh:
            text = fh.read()
    rep = analyse(text, args.medium, args.examples)
    if args.json:
        print(json.dumps(rep, ensure_ascii=False, indent=2))
    else:
        print_report(rep)


if __name__ == "__main__":
    main()
