# International Organizations Research

A companion research infrastructure repository for the International Organizations knowledge series.

This repository supports structured research on international organizations, mandates, membership systems, voting rules, development finance, humanitarian systems, UNRWA, human-rights documentation, South-South institutions, debt and development alternatives, open-source evidence, independent reporting, civilian-harm monitoring, source hierarchy, article-roadmap planning, and SQL-backed mapping of global governance institutions.

## Quick Start

```bash
sqlite3 international_organizations.db < sql/schema.sql
sqlite3 international_organizations.db < sql/seed.sql
sqlite3 international_organizations.db < sql/views.sql
python3 python/export_article_roadmap.py --db international_organizations.db --output outputs/article-roadmap.md
python3 python/export_maps.py --db international_organizations.db --output-dir outputs
```
