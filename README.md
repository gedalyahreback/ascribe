# Ascribe by The TechnoScribe

AI-powered GTM engineering platform for commercial intelligence, account enrichment, CRM integration, lead qualification, workflow automation and revenue analytics. Includes a modular Answer Engine Optimization (AEO/GEO) research engine.

**Status: architecture baseline plus standalone local Lead Radar prototype.** The AEO research engine, shared CRM synchronization, and production deployment remain planned.

## Purpose

Build and validate a practical, evidence-driven GTM system using The TechnoScribe as an initial business case. Connect market research to accountable business workflows while developing reusable capabilities in CRM engineering, AI orchestration, APIs, webhooks, data engineering and revenue operations.

## Architecture

| Layer | Planned capabilities |
| --- | --- |
| Intelligence | AEO, market and demand intelligence, account discovery and enrichment |
| Processing | ICP development, segmentation, qualification, competitive positioning, content gaps |
| Execution | HubSpot synchronization, n8n workflows, approved outreach, content strategy, routing |
| Measurement | Conversion analytics, attribution, AI visibility trends, cost and reliability |

AEO is an internal module, not a separate product or repository. The Payload and WhatsApp Intelligence remain separate systems with authorized, documented integration boundaries. AI-generated recommendations are research observations, not verified demand or buying signals.

## Consolidated components

- [Lead Radar prototype](modules/demand-intelligence/lead-radar/README.md): local discovery, CSV intake, prospect review and export.
- [Relationship intelligence](modules/account-enrichment/relationship-intelligence/README.md): LinkedOut concept migrated to account enrichment. No private contact data or legacy credentials included.

## Project documentation

- [Unified 12-week roadmap](docs/roadmap.md)
- [Architecture and integration boundaries](docs/architecture/overview.md)
- [AEO module specification](modules/aeo-intelligence/README.md)
- [First research configuration](research/templates/technoscribe-aeo-baseline.json)

## Implementation direction

Python, JavaScript/TypeScript, SQL, PostgreSQL/Supabase, HubSpot, n8n, and interchangeable LLM providers. Build the core and a small AEO proof of concept in parallel; integrate only after the methodology is validated. Dashboard and MCP are later milestones, not prerequisites.

## Public repository policy

Use synthetic fixtures and public research only in Git. Keep credentials, private CRM/contact records, client material, private chat messages, production logs and raw restricted datasets in authorized private systems. Never commit them. Review outbound communications and paid research execution before triggering them.

See [LICENSE](LICENSE) for licensing.
