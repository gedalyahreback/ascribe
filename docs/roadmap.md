# Unified GTM engineering roadmap

Updated 2026-12-08. This supersedes the earlier roadmap sequencing while preserving its original commercial intelligence, CRM, orchestration, qualification, outreach, routing, analytics and reliability objectives. All milestones are planned, not completed. Weeks are effort targets, not delivery guarantees.

| Week | Focus | Acceptance evidence |
| --- | --- | --- |
| 1 | Architecture and data modeling | Document boundaries; versioned schemas; local synthetic fixture; research configuration; environment setup and privacy checks |
| 2 | HubSpot CRM | Sandbox/test account round-trip; contact/company/deal mappings; idempotent upsert and sync audit; no live writes without approval |
| 3 | n8n and APIs | Reproducible workflow exports; webhook validation; retries, deduplication and failure handling; test execution trace |
| 4 | AEO planning and discovery | Domain inventory, five research topics, 60 validated buyer questions, segment coverage and human approval |
| 5 | Multi-engine research | Provider adapters, grounded answers, raw evidence, budgets and scoring; 360-answer target subject to approvals/availability; baseline report |
| 6 | Account discovery and enrichment | Verified company sources, entity resolution, normalization, deduplication and provenance |
| 7 | ICP and lead scoring | Explainable scoring, evidence and freshness rules, calibration and qualified-account review |
| 8 | Demand intelligence | Authorized external inputs (job postings, public announcements, permitted WhatsApp summaries and The Payload records); evidence-separated demand signals |
| 9 | Outreach automation | Personalized draft generation, approval queue, CRM activity recording, consent and opt-out checks; no automatic live sending |
| 10 | Content intelligence | Evidence-linked AEO content gaps and competitive analysis; prioritize recommendations and document uncertainties |
| 11 | Revenue operations | Webhook-driven routing, pipeline stages, conversion measurement, attribution assumptions and reconciliation |
| 12 | Production reliability / v1.0 readiness | Tests, CI, observability, secrets handling, budget limits, recovery, documentation and sanitized end-to-end portfolio demonstration |

## Parallel tracks

**A — GTM infrastructure:** Weeks 1–3 establish the shared storage and workflow layer; subsequent milestones exercise it through discovery, enrichment, CRM and revenue operations.

**B — AEO proof of concept:** Start a lightweight, independently testable script in week 1; validate its methodology in weeks 4–5 before integrating it. Do not build a full dashboard or autonomous agent fleet first. The first benchmark uses the committed template; paid calls require a separate explicit budget and approval.

## Release gates

- v0.1: architecture, data contracts and safe local fixtures.
- v0.2: CRM integration; v0.3: workflow orchestration.
- v0.4: research planning/discovery; v0.5: multi-engine research and enrichment.
- v0.6: ICP scoring and demand intelligence; v0.7: approved outreach.
- v0.8: content intelligence, routing and event-driven revenue workflows.
- v0.9: analytics and attribution; v0.9.5: testing, reliability and security.
- v1.0: reproducible end-to-end demonstration after acceptance checks.

Release numbers are targets, not tags or shipped functionality. The week-by-week table controls sequencing.

## Portfolio evidence

Produce sanitized demonstrations of CRM upserts, webhook and n8n traces, API adapter tests, SQL/data modeling, evidence-based scoring, AI evaluation, human approval gates, attribution, cost controls, retry behavior and measurable outcomes. Record actual implementation and results rather than claiming planned features as professional experience.

## Consolidation baseline

Lead Radar supplies the local demand-discovery prototype and CSV importer. Validate on synthetic fixtures in Weeks 1 and 8. Relationship intelligence (formerly LinkedOut) is a concept for Week 6: approved data intake, entity resolution, evidence-backed organizational charts, and CRM adapters. Preserve original repositories and back up local databases before migration. Existing release gates remain in effect.
