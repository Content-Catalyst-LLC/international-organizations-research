CREATE VIEW v_article_roadmap AS
SELECT priority, status, domain, title, slug
FROM planned_articles
ORDER BY priority ASC, domain ASC, title ASC;

CREATE VIEW v_organization_map AS
SELECT type, domain, name, year, url, notes
FROM organizations
ORDER BY type ASC, name ASC;

CREATE VIEW v_source_register AS
SELECT source_type, institution, title, year, url
FROM source_register
ORDER BY source_type ASC, institution ASC;
