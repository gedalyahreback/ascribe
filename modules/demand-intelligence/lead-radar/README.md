# Ascribe / Lead Radar

Imported from public Lead Radar as a standalone local-first prototype. Python 3.9+; no pip dependencies. From this directory run `python3 server.py` (Windows: `py -3 server.py`); open http://127.0.0.1:8765. Do not expose to a network. Search links and optional provider searches require explicit actions. No automated messages or CRM sync.

## Data migration
Stop the old server, back up its SQLite database, and copy it locally to this directory (or set ASCRIBE_LEAD_DB to the backed-up database path). Do not commit databases, contact CSVs, exports or credentials. Existing legacy first-degree marks need manual review; newly inferred name matches are only possible matches. Import LinkedIn Connections.csv locally; no private LinkedIn API access. Optional Brave discovery requires BRAVE_API_KEY. Bing RSS is experimental; external searches disclose only the chosen search terms to their providers. Location filters are legacy user preferences, not verified location data. No outreach or paid calls are run in tests.

Standalone prototype, not yet integrated into the shared CRM schema or production service. Run `python3 -m unittest discover -s . -p 'test_*.py'` here.
