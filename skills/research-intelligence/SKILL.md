---
name: research-intelligence
description: Use when a Hermes agent must perform public-source research, source scouting, evidence grading, competitor/tool comparison, community-signal analysis, or decision-ready brief writing without private data or credentials.
version: 1.4.0
author: Aleksei Ulianov / Sprut_AI
license: MIT
metadata:
  hermes:
    tags: [research, public-source, evidence, osint-public, source-scouting, decision-briefs]
    related_skills: [youtube-research-pack]
---

# Research Intelligence

## Overview

This skill turns a Hermes agent into a careful public-source researcher. It is optimized for comparing tools, vendors, repositories, products, papers, market signals, community pain, and public claims.

The operating rule is simple: collect enough evidence for the decision, not enough links to look busy. Facts, weak signals, hypotheses, and interpretation must be kept separate when the answer affects money, risk, implementation, reputation, or public claims.

## When to Use

Use for:

- tool, repository, model, vendor, or product comparison;
- public GitHub/project traction checks;
- official docs/changelog/release research;
- community pain and adoption scouting;
- public OSINT-style due diligence on companies, products, or public claims;
- research briefs for implementation, purchase, positioning, or watch/reject decisions;
- recurring watchlist design, but only when the user explicitly asks for monitoring.

Do not use for:

- private-account scraping;
- bypassing login walls, paywalls, CAPTCHAs, or access controls;
- collecting secrets, credentials, private exports, or personal data;
- legal/medical/financial conclusions without qualified review;
- public posting, registration, payment, joining, following, liking, DMing, or emailing without explicit approval.

## Screening scientific studies

When asked which papers meet a condition, state the conditions first. For an author-run experiment require the right system, an actual run by the authors, and a result of that run. For each supplied paper give **include**, **exclude** (the available source establishes a mismatch), or **unclear** (evidence is missing). Keep all supplied papers, not just the hits. Cite the version and section, sentence or cell; distinguish measured from modelled results, authors' findings from cited work, and preprints from peer-reviewed papers. Respect abstract-only and offline limits. Return verified items even when another source cannot be read.

No companion is required. If this installation has enabled SPRUT Search, use its native `research` tool or the `sprut-search-call` terminal command for public paper discovery. Open its `first_check.url` (full report: `answer_context.first_check.url`) and verify the passage before citing it. For a disputed statement with a DOI use `verify_claim`; for a specific table use `read_table`. A record or review passage is a lead, not a verdict. After an insufficient result, do not rephrase and retry: read a permitted primary source or report the gap. Never install tools on the user's behalf or send private context. If SPRUT is unavailable, use the normal primary-source route. Skip SPRUT for prices, general web, GitHub traction and community questions. See [setup and example](references/science-mode.md).

## Core Research Loop

1. **Frame the decision.** Name the user decision: adopt, buy, compare, reject, watch, implement, contact, investigate, or hand off.
2. **Choose the mode.** Use `references/research-modes.md` to select `quick_fact`, `deep_research`, `repo_tool`, `community_pain`, `live_visual`, or `monitoring_design`.
3. **Build the source ladder.** Pick source classes before searching.
4. **Ingest documents when needed.** For public PDFs, DOCX, PPTX, spreadsheets, HTML, EPUB, or inspected trusted document bundles, create a Markdown analysis copy with `markitdown-document-ingestion` before summarizing.
5. **Collect dated facts.** Include timestamps for volatile data like stars, downloads, prices, package versions, and community metrics.
6. **Group source lineages.** Copies, syndications, mirrors, and posts repeating one announcement count as one evidence lineage until independent reporting or data is shown.
7. **Triangulate important claims.** Decision-relevant claims need primary or structured evidence plus another independent lineage when safely available.
8. **Seek a counterexample.** Check failure terms, negative cases, limitations, and evidence that could change the decision.
9. **Classify signal strength.** Use fact / claim / weak signal / hypothesis / interpretation.
10. **Browser-check the shortlist.** Use a real browser, DOM extraction, or vision for dynamic/social/visual pages when live state matters.
11. **Run the evidence gate.** Fix gaps or label limitations before final answer.
12. **Return the next move.** A good brief ends with a practical action.

## Mode Router

Choose the smallest sufficient research mode before collecting sources. A one-fact check must not grow into a deep report, while a consequential or disputed decision must not be answered from snippets. The full mode contract and stop rules live in `references/research-modes.md`.

## Source Lineage and Counterexamples

Source count is not evidence count. Treat these as one lineage unless they add independently collected facts:

- articles copying the same press release;
- mirrors and syndicated posts;
- social posts linking the same announcement;
- multiple pages citing one benchmark without new measurements.

For every decision-relevant claim:

1. identify the primary or structured source;
2. identify another independent lineage when safely available;
3. look for a concrete counterexample or record where you searched and found none;
4. lower confidence when access gaps prevent that check.

Use `helpers/evidence_lineage_check.py` with a `research-run/v1` JSON artifact when a deep result must be repeatable or independently reviewed.

```bash
python3 helpers/evidence_lineage_check.py examples/research-run-source-lineage.json --json
```

## Source Ladder

Use the highest-value source classes first:

1. **Primary sources:** official docs, repositories, changelogs, release notes, pricing pages, standards, papers, product pages, government/regulator pages.
2. **Structured public data and documents:** GitHub API, npm/PyPI metadata, Docker tags, package registries, RSS/Atom, public JSON endpoints, datasets, PDFs, DOCX/PPTX/XLSX, CSVs, and inspected trusted document bundles converted to Markdown when useful.
3. **Community ground truth:** Hacker News, Reddit, GitHub issues/discussions, forums, Stack Exchange, public Discord/Telegram mirrors only when accessible without login.
4. **Search pivots:** exact phrases, domain searches, local-language terms, author names, repo names, company IDs, package names, error strings, quoted claims.
5. **Browser verification:** real page state, dates, author identity, comments, visible metrics, UI, login wall, blocked state, screenshots, current context.

## Safe Source-Reach Stack

Default source reach is zero-secret and read-only. Use public layers first and label degraded access instead of reaching for cookies.

Allowed by default:

- Hermes web search/extract for ordinary pages, docs, feeds, and public APIs.
- Browser verification for live page state, visible metrics, comments, UI, visual context, and blocked/login-wall evidence.
- Jina Reader URL mode for readable public pages.
- `yt-dlp` metadata and public subtitle/transcript checks without cookies.
- GitHub public web/API checks; authenticated `gh` is optional, not required.
- Reddit public page/search/JSON when available, then old Reddit/Jina/search fallback.
- RSS, Atom, public JSON, package registries, public documents, and official unauthenticated endpoints.

Approval-gated:

- GitHub login/token setup.
- X/Twitter, Reddit OAuth/login/cookies, XHS, Bili, LinkedIn, WeChat, Weibo, Douyin, or similar account/session tools.
- Exa/API-key tools, paid APIs, trials, payments, MCP registration, or local agent config mutation.
- Browser cookie/profile extraction.
- Join/follow/like/comment/post/reply/DM or any other account action.

## YouTube research

Load `youtube-research-pack` when the task depends on YouTube search, channels,
playlists, video metadata, subtitles, comments, visual framing, or a persistent
YouTube radar. Use `helpers/youtube_research.py` for bounded quick work. The
optional public `youtube-intelligence-stack` companion is the deep collector;
it is not installed or authenticated automatically.

Keep metadata, transcripts, comments, visuals, and external corroboration as
separate evidence layers. Missing subtitles or comments lower coverage but do
not invalidate independently verified metadata. Public comments may contain
personal identifiers: collect only when necessary and summarize themes without
exporting author IDs or profile URLs.

For brittle public/social surfaces, include this block in the final brief when relevant:

```text
Source reach:
- source classes used: web/browser/API/Jina/yt-dlp/RSS/etc.
- access state: public / degraded / blocked / login_required
- coverage gaps: transcripts/comments/search/API/rate-limit
- approval needed: yes/no + exact reason
- confidence impact: what evidence remains weak because of access limits
```

Before serious research, run the optional local doctor from the repository root:

```bash
python3 helpers/source_reach_doctor.py
```

## Document ingestion

For public research files, use the companion `markitdown-document-ingestion` skill when available. Convert documents into Markdown analysis copies before extracting claims or writing a brief.

Good targets:

- public PDFs, reports, papers, policy documents and manuals;
- DOCX / PPTX / XLSX files supplied as public evidence;
- HTML, CSV, JSON, XML, EPUB, and trusted small ZIP bundles only after size/file-count/path inspection.

After conversion, record the ingestion state:

```text
Document ingestion:
- original: <file/source>
- converted copy: <path if saved>
- status: complete / partial / OCR-needed / degraded
- caveat: <tables/pages/images/comments that may be missing>
```

The original document remains source-of-truth. The Markdown copy is only for analysis. Scanned PDFs may need OCR; archives need provenance and path/size inspection; label those gaps instead of pretending full extraction succeeded.

## Search Tactics

- Search by use case and symptom, not only product names.
- Use exact phrases from claims, README snippets, error messages, and pricing language.
- Search negative terms: `not working`, `refund`, `scam`, `issue`, `complaint`, `lawsuit`, `broken`, `expensive`, `blocked`.
- Search local-language variants where relevant.
- For GitHub projects, check README, license, releases, issues, recent commits, package registries, and forks before judging traction.
- For popularity claims, caveat stars/downloads as proxies, not proof of usage.

## Evidence Gate

Before finalizing, answer:

- What decision does this research support?
- Which source classes were checked?
- Which sources are primary or high-signal?
- How many independent source lineages support the decision?
- Did copied announcements or mirrors get collapsed into one lineage?
- What is the strongest counterexample, or where was it sought?
- What is fact vs interpretation?
- Is the data fresh enough?
- What is the main caveat?
- What would change the answer?
- What is the next move?

Verdicts:

- `PASS` — enough evidence for the decision.
- `PASS_AFTER_FIX` — usable after small fixes already made.
- `BLOCKED` — required evidence unavailable or coverage too weak.
- `N/A` — not evidence-sensitive.

## Output Templates

For quick answers:

```text
Verdict:
- <one-line decision>

Evidence:
- <source/date/fact>
- <source/date/fact>

Source lineages:
- <which pages belong to the same underlying source>

Counterexample:
- <strongest contrary case, or where it was sought>

Interpretation:
- <what it means>

Caveat:
- <main limitation>

Next move:
- <practical action>
```

For deeper work, use `templates/research-brief.md` and `templates/source-ledger.md`.

## Public OSINT Boundaries

Allowed by default:

- public web pages;
- official APIs and feeds;
- public repositories and package metadata;
- public forums and comments visible without login;
- public PDFs, documents, datasets, registries, and inspected trusted document bundles within the archive rules above;
- browser verification of public pages.

Requires explicit user approval:

- login, signup, email/phone verification, 2FA, joining groups, following accounts;
- paid access, trials, purchases, subscriptions;
- using private cookies, private exports, private channel logs, or account sessions;
- posting, commenting, liking, DMing, contacting people;
- collecting sensitive personal data.

Forbidden:

- bypassing access controls;
- credential harvesting;
- stealth scraping behind authentication;
- doxxing or invasive personal profiling;
- presenting unverified allegations as facts.

## Common Pitfalls

1. **Link dumps.** A list of links is not research. Synthesize into a decision.
2. **Community post as truth.** Treat forums as experience signals until corroborated.
3. **Stars as adoption proof.** Stars are attention, not usage.
4. **No source freshness.** Volatile numbers need a collection date.
5. **Ignoring blocked coverage.** Say `Reddit blocked`, `GitHub API rate-limited`, or `login wall` instead of hiding it.
6. **Over-searching after enough evidence.** Stop when the decision is supported and caveated.
7. **No next move.** Research should end with an action, not just information.
8. **Private data creep.** Do not import local memories, sessions, customer notes, or owner-specific source lists into public research.
9. **Source-count inflation.** Five copies of one announcement are one evidence lineage.
10. **Confirmation-only research.** A decision-relevant claim needs a counterexample search or an explicit explanation of why it is not applicable.

## Verification Checklist

- [ ] Decision frame is explicit.
- [ ] Source ladder was chosen before collection.
- [ ] Primary/high-signal sources were checked where possible.
- [ ] Copies and syndications were grouped by source lineage.
- [ ] Decision-relevant claims use independent lineages rather than page count.
- [ ] A counterexample was found or the unsuccessful search was recorded.
- [ ] Facts, claims, weak signals, hypotheses, and interpretation are separated.
- [ ] Volatile metrics include date/time.
- [ ] Browser verification was used when live state mattered.
- [ ] Coverage limitations are labeled.
- [ ] No private data, credentials, cookies, sessions, or login-gated scraping were used.
- [ ] Final answer includes caveat and next move.
