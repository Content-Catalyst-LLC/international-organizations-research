CREATE TABLE organizations (
  organization_key TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  type TEXT,
  domain TEXT,
  year INTEGER,
  url TEXT,
  notes TEXT
);

CREATE TABLE planned_articles (
  slug TEXT PRIMARY KEY,
  title TEXT NOT NULL,
  status TEXT,
  domain TEXT,
  priority INTEGER
);

CREATE TABLE source_register (
  source_key TEXT PRIMARY KEY,
  title TEXT NOT NULL,
  institution TEXT,
  year TEXT,
  source_type TEXT,
  url TEXT
);
