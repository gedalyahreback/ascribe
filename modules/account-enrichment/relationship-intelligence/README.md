# Relationship intelligence (LinkedOut concept)

Consolidates the legacy concept into Ascribe's account-enrichment and CRM roadmap. LinkedOut was a design outline only, not a runnable implementation.

- Contacts: normalize and deduplicate authorized LinkedIn connection exports, spreadsheets, and other permitted sources. Retain provenance and human confirmation of matches.
- Company discovery: identify employees and roles using authorized APIs, public evidence, or user-provided data; no scraping private accounts or bypassing platform restrictions.
- CRM: map records to Ascribe's canonical Contact and Account contracts, with HubSpot as the planned system of record; validate and preview imports before approved sync.
- Authentication/integrations: evaluate LinkedIn, Xing, Salesforce, and Google through official permitted API scopes; no credentials or production access in this repository; no commitments about current API availability.
- Org chart: represent roles and reporting links with evidence, confidence, and unknown states; infer proposed hierarchy only with review and avoid presenting guesses as verified.

Lead Radar is an initial local prototype for CSV intake and prospect discovery; this module describes the next implementation phase, not completed functionality. The connectors, CRM writes, and organization charts remain planned. Use synthetic fixtures only in Git and retain human approval for outbound actions.
