# AEO / GEO intelligence module

Status: specification, not implementation. Independent research design based on public AEO concepts; no claim to reproduce a vendor's private scoring or technology.

## Objectives

Measure how answer engines represent a company, category and competitors; discover likely content gaps and positioning opportunities; produce evidence-backed recommendations. Do not present synthetic buyer prompts as observed buyer behavior, search volume or demand.

## Initial benchmark

Use [The TechnoScribe baseline template](../../research/templates/technoscribe-aeo-baseline.json): six markets, seven custom dimensions (54 values), 60 segment values including markets, five topics. Preserve the saved segmentation, while marking overlapping categories and emerging services explicitly. Auto-discovered filters are suggestions until reviewed.

The target is 60 unique questions × three API providers × two independent repetitions = 360 planned answers. Start with a smaller smoke test, then run the approved benchmark. Topic names are generated and approved, not assumed to be the five topics from any third-party tool.

## Pipeline and acceptance criteria

1. Domain and market inventory: public sources, company/product names and aliases, established vs emerging capabilities, competitors and source timestamps.
2. Planning: propose five topics; generate optional additional segmentation with definitions; review taxonomy overlap.
3. Sampling: choose realistic, neutral questions across markets, services, industries, buyer functions and stages. Multi-label tag questions; balance coverage, avoid full Cartesian expansion, record uncovered segments. Separate branded and unbranded questions and buyer-journey stages. Freeze the approved prompt set with IDs and version.
4. Execution: use interchangeable OpenAI, Google Gemini and Anthropic Claude API adapters with web grounding where available; no brand injection into unbranded prompt context. Record provider/model, settings, grounding, scenario and actual run environment, response, citations, usage, timestamp and failures. Set hard budget and call limits; no paid run without approval. API outputs are not necessarily equivalent to consumer apps; country prompts are scenario targeting, not verified geolocation.
5. Extraction and evaluation: normalize entities and citations, preserve evidence spans, apply versioned scoring rules and manually review a stratified sample. Validate factual claims against public sources; record unsupported claims and source access limitations.
6. Reporting: show denominators, sample sizes, engine/segment results, repeat agreement, failures and limitations. Trace every metric and recommendation to evidence. Export JSON/CSV and a readable baseline report before building a dashboard.
7. Content analysis: compare supported claims and public content inventory to answer gaps; propose prioritized pages, case studies and source corrections with rationale. Content simulations remain experimental; do not promise changes in future AI answers.

## Metric definitions (v0 proposal)

- Unbranded mention rate = valid unbranded answers naming the brand / valid unbranded answers.
- Unbranded recommendation rate = valid unbranded answers explicitly recommending the brand / valid unbranded answers.
- Owned-source citation rate = valid answers citing at least one verified owned domain / valid answers. Report separately by grounding availability and prompt cohort.
- Competitor mentions = count and frequency of normalized competitor entities; distinguish recommendation from incidental mention.
- Verified claim accuracy = supported assessable brand claims / assessable brand claims; report unsupported, contradicted and unassessable separately.
- Repeat agreement = agreement on binary mention/recommendation labels among valid repeated answers, by prompt/provider.
- Cost per valid answer = attributable execution cost / valid answers; separately account for planning and analysis costs.

Use null/not applicable for empty denominators; do not interpret provider failures as negative observations. Never compare trend points without documenting changes in prompt set, provider, model, dates, or search mode.

## Initial engineering backlog

- [ ] Validate template and plan schemas; create deterministic offline fixtures.
- [ ] Implement planner, deduplication and coverage report.
- [ ] Implement mock provider and budget guard before live adapters.
- [ ] Add provider adapters and evidence store; handle timeouts and partial runs.
- [ ] Implement scoring, manual review and report export.
- [ ] Validate usefulness with a controlled benchmark, then integrate with shared intelligence contracts.
- [ ] Later: historical monitoring, dashboard, content simulation experiments and MCP.

The research engine must be runnable independently of CRM, outreach and UI; integrations consume its approved findings, never synthetic signals as lead intent.
