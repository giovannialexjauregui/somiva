# Data schema

Every measurement becomes one **normalized event**. Raw files are kept unchanged and linked from each event.

| Field | Type | Meaning |
|---|---|---|
| `event_id` | string (UUID) | Unique ID for this record |
| `subject_id` | string | Pseudonym, never a real name |
| `observed_at` | ISO 8601 UTC | When the body was measured |
| `received_at` | ISO 8601 UTC | When the hub received it |
| `time_zone` | IANA name | Local zone at the time |
| `source` | string | Device or input, with firmware if known |
| `metric` | string | What was measured, from the list below |
| `value` | number or string | The measurement |
| `unit` | string | Unit of `value` |
| `quality` | enum | `valid`, `questionable`, `artifact`, `missing` |
| `raw_ref` | string | Path to the untouched raw record |
| `transform` | string | Adapter and version that produced this event |
| `provenance` | enum | `observed`, `self_report`, `derived`, `synthetic` |
| `consent_scope` | enum | `private`, `shareable_summary`, `research_export` |

Starting metrics: `heart_rate`, `steps`, `sleep_duration`, `body_weight`, `body_fat_pct`, `meal_note`, `water_intake`, `caffeine_note`, `energy_rating`, `mood_rating`, `eeg_band_power`.

Machine-readable versions: `schema/event.schema.json` (JSON Schema) and `schema/sqlite.sql` (database table).
