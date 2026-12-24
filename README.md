# SOMIVA

**Your body. Your data. Your intelligence.**

This repository is the open foundation for SOMIVA (Sovereign Omnimodal Modeling and Intelligence for Vital Adaptation): an open, offline system that keeps wearable, body-composition and brain (EEG) data at home, under the owner's control. It brings data from devices that normally live in separate apps and clouds into one encrypted local store, runs transparent analysis on the person's own hardware, and only shares what the person chooses.

SOMIVA is a research and technology project. **It is not a medical device, does not diagnose anything and does not replace clinicians.**

![Today vs SOMIVA](assets/01-problem.png)

## Status

Honest status, updated December 2026.

| Piece | Status | Notes |
|---|---|---|
| Direct Hume Band connection (Bluetooth) | Working prototype | Built in my earlier Ánimo project, without the maker's app |
| Direct Hume Body Pod connection | Working prototype | Weigh-ins read into the same dashboard |
| Unified local dashboard | Working prototype | Body, activity and mood notes in one view |
| Offline capture test | Passed December 16, 2026 | Ánimo on an iPhone in airplane mode, recorded on video |
| Common data schema | Draft, in this repo | `schema/` |
| Synthetic data generator | Working, in this repo | `tools/generate_synthetic.py` |
| Offline sleep demo: encrypted test vault, one connector, local AI in goose | Working, in this repo | [`demo/`](demo/README.md); made-up data, answered with the Wi-Fi off on December 23, 2026 |
| Full vault, open device connectors, basic local agent | Planned | Not built yet; see the roadmap |
| EEG adapter | Proposed | For the research year below; not part of the first open release |
| CORE home-hub hardware | Concept | Drawings only |

This repository starts with the parts that are safe to publish now: the data format, the architecture, the privacy plan, a synthetic dataset and a first offline demo.

## See it work offline

![The Wi-Fi is turned off, then goose answers: You slept for 7 hours and 10 minutes](demo/offline-demo.gif)

A 25-second recording ([download the video](demo/offline-demo.mp4)). The Wi-Fi goes off, and [goose](https://github.com/aaif-goose/goose) answers "How did I sleep last night?" from an encrypted test vault, using a small AI model on the same computer. The data is made up. To run it yourself, see [`demo/README.md`](demo/README.md).

## What is open and what is separate

- **Open, planned for this repository:** the vault, connectors for devices that use open Bluetooth health standards, file imports and a basic agent that answers simple questions offline. MIT license.
- **Separate, not in this repository:** the Ánimo app and its device code, the finished SOMIVA home product and the wearables. These are my own products.

The device connections, dashboard and offline test in the table above are work inside Ánimo. That code is not part of the first open release.

## How it works

![Architecture](assets/02-architecture.png)

1. **Device adapters** read each device directly (Bluetooth LE, USB or file import), add units, clock corrections and quality flags.
2. **Encrypted vault** keeps raw files unchanged and normalized events in SQLite.
3. **Feature pipeline** computes daily, versioned, reproducible features and personal baselines.
4. **Local AI** (a small model running on the person's own machine) explains results that tested statistical code has already calculated, and cites the records it used.
5. **Policy gate** checks consent, uncertainty and safety wording before anything is shown, and is the only way data can be exported.

More detail: [`docs/architecture.md`](docs/architecture.md)

## Principles

- No mandatory subscription for access to your own data.
- No required account, cloud upload, ads or data sales.
- Every number traces back to a raw record, with device, time, unit and quality.
- Gaps stay visible; missing data is never silently filled in.
- Describes change against your own usual range; no judging scores or streaks.
- You decide what leaves, with a preview first.

Privacy plan and tests: [`docs/privacy.md`](docs/privacy.md)

## Example research question

> Is a late evening meal associated with shorter sleep and lower next-morning energy for this person, and does adding sleep, activity and EEG features predict next-morning energy better than simple baselines on days the model never saw?

Method, outcomes and limits: [`docs/research-question.md`](docs/research-question.md)

## Try the synthetic data

No real health data is included anywhere in this repository.

```bash
python tools/generate_synthetic.py --days 100 --seed 17 --out examples
```

This writes `examples/daily_features.csv` (one row per day, with realistic gaps) and `examples/events.jsonl` (normalized events in the SOMIVA schema). It needs only Python 3.9+ and no extra packages.

## Related work

SOMIVA builds on a long tradition of open health and self-tracking tools rather than replacing them. Projects such as Gadgetbridge (using some wearables without the vendor's cloud) and OpenBCI (open EEG hardware and software) show that open, user-controlled alternatives are possible for individual devices. SOMIVA's focus is the layer above: one private, offline place that combines several kinds of body and brain data, with transparent analysis and a research method designed for a single person over time.

## Roadmap for the open release

1. Encrypted vault and data format, tested with the synthetic data and the network off.
2. Connectors for open Bluetooth health standards, and file imports.
3. A basic local agent that answers simple questions from the vault, with published test questions and scores.
4. Outside security review, fixes, an install guide and written findings.

## Proposed research year (June 2027 to May 2028)

This is the plan I proposed for a research fellowship. It isn't funded or confirmed. It would build on the open release above, and no work would be paid for twice.

- **Q1 (June to August 2027):** open and document device adapters, starting with devices whose terms allow it; connect them to the encrypted vault and a dashboard; privacy threat model; begin ethics and safety review.
- **Q2 (September to November 2027):** on-device AI that explains tested statistics; one EEG headset adapter; usability and reliability tests; a first CORE / 001 alpha.
- **Q3 (December 2027 to February 2028):** if ethics review approves, begin a 100-day feasibility pilot that runs into Q4; otherwise, tests with synthetic data and on the bench.
- **Q4 (March to May 2028):** open reference release, methods, limitations, installation guide, synthetic dataset and a public workshop.

## Give feedback

If you track your health with more than one device, I'd like to hear from you: [`docs/community-feedback.md`](docs/community-feedback.md).

## Author

Giovanni Jauregui, designer and fabricator, San Francisco. Digital Fabrication Studio Manager at California College of the Arts.

## License

Code: MIT (see `LICENSE`). Documentation and diagrams may be reused with attribution.
