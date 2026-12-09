# Architecture

Everything runs inside the person's home and works with the internet turned off.

![Data pipeline](../assets/12-data-pipeline.png)

## Components

| Component | Job | First version |
|---|---|---|
| Device adapters | Read each device directly; add units, clock offset, quality flag, provenance | Python; Bluetooth LE (Hume Band, Hume Body Pod), file import for EEG |
| Raw store | Keep every original packet or file unchanged, with a hash and time | Files on an encrypted disk |
| Event store | One normalized row per measurement | SQLite (`schema/sqlite.sql`) |
| Signal store | Large time series such as EEG | EDF / BIDS-style files, Parquet |
| Feature pipeline | Daily features, rolling personal baselines, quality summaries | Versioned Python; same inputs give the same outputs |
| Statistics tools | Tested, deterministic calculations (baselines, lagged associations, holdout tests) | Python + SQL with known-answer tests |
| Local AI | Explains results from the statistics tools in plain language and cites record IDs | Small quantized model, llama.cpp-class runtime |
| Policy gate | Consent scope, uncertainty wording, safety wording, audit log | Rules checked before display or export |
| Interfaces | Phone or computer screen over a local link | Browser UI served by the hub |

## Rules the design follows

- The language model never calculates numbers; it only explains numbers the tested tools produced.
- The model is not trained or fine-tuned on a person's records by default.
- No component needs a cloud endpoint to work.
- The only path out of the home is an export the person reviews and approves.

## Hardware

The first CORE runs on an existing computer. A dedicated home hub (CORE / 001) is a concept: a small enclosure with a visible network-status light, a physical pause switch and a lock, using certified off-the-shelf power. Target: 16–32 GB RAM, 512 GB–1 TB encrypted SSD, Bluetooth LE, USB and optional private network.
