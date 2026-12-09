# Privacy plan and tests

Local storage reduces exposure. It is not a promise of perfect security, so each protection comes with a test that can be run and recorded.

## Protections

1. **Encrypted at rest:** the vault lives on an encrypted disk.
2. **Local unlock:** access needs a local unlock; profiles have their own keys.
3. **Internet off by default:** no component needs a network connection to work.
4. **Export gate:** data leaves only through an export the person previews and approves, with a chosen scope and an expiry.

## Acceptance tests

| Test | Pass condition |
|---|---|
| Network audit | Zero unintended outbound connections during a full capture-and-analysis session |
| Locked device | Data cannot be read without the local unlock |
| Export check | The exported file contains only the records the person selected |
| Deletion | Deleting records also removes their derived features |
| Backup restore | An encrypted backup restores intact on a clean machine |
| Supply chain | Packages and model files are pinned and their hashes checked |

## What stays private, what can be public

| Private by default | Public candidates |
|---|---|
| Raw EEG, mood notes, medical records, identity, location, device secrets | Synthetic data, data schema, analysis code, benchmarks, install docs |
| Personal baselines and model memory | General baseline and quality-control methods |
| Clinical reports and safety plan | Aggregated findings only after a disclosure review |

Private data is never uploaded to AI services to draft results.
