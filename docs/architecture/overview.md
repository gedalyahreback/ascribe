# Modular architecture

## Decision

One GTM Engine repository with independently testable modules and shared infrastructure. AEO research is a module within the platform; existing external projects remain independent. Start as a modular monolith / scripts plus adapters rather than distributed microservices.

## Data flow

```mermaid
flowchart TD
  A[AEO research] --> P[Evidence and intelligence processing]
  M[Market intelligence] --> P
  D[Verified demand signals] --> P
  E[Account discovery and enrichment] --> P
  P --> S[ICP, scoring and opportunity review]
  P --> C[Content strategy]
  S --> H[Human approval]
  H --> G[CRM and GTM workflows]
  G --> R[Revenue and performance analytics]
  R --> P
```

AI visibility observations and real demand evidence must be stored separately. AEO research may suggest a positioning hypothesis; a qualified opportunity requires independent, attributable evidence. Observed CRM outcomes inform future experiments without silently altering benchmark definitions.

## Planned directory layout

| Path | Responsibility |
| --- | --- |
| modules/aeo-intelligence/ | Research planning, sampling, execution, evaluation |
| modules/market-intelligence/ | Public market, product and competitor research |
| modules/demand-intelligence/ | Authorized buying and hiring signals |
| modules/account-enrichment/ | Entity discovery and resolution |
| modules/lead-scoring/ | ICP and evidence-backed qualification |
| modules/content-strategy/ | Evidence-backed positioning and content recommendations |
| modules/outreach/ | Drafts, approval queues and sequences |
| modules/revenue-analytics/ | Pipeline, conversions and attribution |
| integrations/ | HubSpot, n8n, LLM providers, The Payload, WhatsApp Intelligence, Google Workspace adapters |
| core/ | Data contracts, persistence, orchestration, security and monitoring |
| research/ | Versioned templates, benchmark definitions and evaluation fixtures |
| apps/ | API and dashboard when justified |
| docs/ | Architecture, decisions, implementation guides and case studies |

Lead Radar is now a standalone local prototype under modules/demand-intelligence/lead-radar/. The relationship-intelligence concept under modules/account-enrichment/relationship-intelligence/ is a specification. These are not yet integrated with canonical data contracts; remaining paths are intentional future structure.

## Shared contracts (planned)

- ResearchTemplate and ResearchPlan: immutable version, topics, filters, approved prompts, budget and execution policy.
- ResearchRun and AnswerObservation: prompt ID, provider/model, environment, timestamp, market scenario, repetition, raw response reference, source URLs, token/search usage, costs and error status.
- EvidenceRecord: source, timestamp, observation type (simulated AI output vs verified external evidence), confidence, access restrictions and provenance.
- Account, Contact, DemandSignal and Opportunity: canonical IDs, source evidence, freshness, deduplication keys and qualification state.
- ActionDraft, Approval, WorkflowEvent and Outcome: action, approval identity/state, idempotency key, status and linked CRM identifiers.

Persist in PostgreSQL/Supabase (planned), with migrations and explicit access policies. Treat provider adapters and CRM/workflow APIs as replaceable interfaces. Keep provider credentials server-side; enforce tenant/record boundaries and never place private data in public fixtures.

## Integrations

HubSpot is the planned CRM system of record for contacts, companies, deals and activities. n8n handles approved workflow triggers and orchestration; the engine owns research contracts and scoring. The Payload supplies relevant authorized public company/product intelligence, and WhatsApp Intelligence supplies authorized, minimized signals, not raw private group conversations. Integrate through documented, permissioned interfaces or exports; none of these integrations is implemented yet. MCP and webhooks should expose narrow, auditable capabilities with authorization.

## Reliability and safety

Default dry-run for paid or outbound actions; require explicit approval and budget. Use bounded retries, rate limits, durable job state, idempotency, audit trails, redaction and failure reporting. Treat retrieved websites and LLM output as untrusted data, never executable instructions. Report failed and unavailable observations separately from negative brand visibility.
