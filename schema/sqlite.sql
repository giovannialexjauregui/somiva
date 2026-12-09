-- SOMIVA event store (SQLite)
CREATE TABLE IF NOT EXISTS events (
  event_id      TEXT PRIMARY KEY,
  subject_id    TEXT NOT NULL,
  observed_at   TEXT NOT NULL,          -- ISO 8601 UTC
  received_at   TEXT,                   -- ISO 8601 UTC
  time_zone     TEXT,
  source        TEXT NOT NULL,
  metric        TEXT NOT NULL,
  value         TEXT NOT NULL,          -- stored as text; numeric metrics cast on read
  unit          TEXT NOT NULL,
  quality       TEXT NOT NULL CHECK (quality IN ('valid','questionable','artifact','missing')),
  raw_ref       TEXT,
  transform     TEXT,
  provenance    TEXT NOT NULL CHECK (provenance IN ('observed','self_report','derived','synthetic')),
  consent_scope TEXT NOT NULL CHECK (consent_scope IN ('private','shareable_summary','research_export'))
);

CREATE INDEX IF NOT EXISTS idx_events_metric_time ON events (metric, observed_at);
CREATE INDEX IF NOT EXISTS idx_events_subject_time ON events (subject_id, observed_at);
