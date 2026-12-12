# QuantumGenie · PQC Regulatory Tracker

Search machine-readable post-quantum migration milestones by jurisdiction, authority and scope.

## Find a planning milestone

    python3 query.py region=ca
    python3 query.py target=2031
    python3 query.py region=eu target=2030

A UK planning goal, a Canadian federal reporting obligation and a European roadmap have different audiences. Review the scope and follow the source before using an entry. This is a starter directory, not a legal determination. Missing jurisdictions have no coverage here.

Targets preserve the authority's granularity (YYYY or YYYY-MM). A year alone carries no inferred day. For annual reporting the target marks the first cycle. Recheck the original document before relying on dates.

## Data contract

[milestones.json](milestones.json) is a JSON array. Each row has nonempty fields `id`, `region`, `authority`, `scope`, `status`, `target`, `action`, `source`. Filters are case-insensitive exact matches joined with AND. The CLI prints JSON, including an empty array for no matches. An invalid filter returns exit code 2.

## Entries

- [uk-1](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines) · 2028 · UK NCSC · Define objectives, complete discovery and plan migration.
- [uk-2](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines) · 2031 · UK NCSC · Complete priority migrations and refine the remaining plan.
- [uk-3](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines) · 2035 · UK NCSC · Complete the transition across systems and services.
- [ca-1](https://www.cyber.gc.ca/sites/default/files/itsm.40.001-migration-post-quantum-cryptography-government-canada-e.pdf) · 2026-04 · Canadian Centre for Cyber Security · Prepare the first departmental migration plan.
- [ca-2](https://www.cyber.gc.ca/sites/default/files/itsm.40.001-migration-post-quantum-cryptography-government-canada-e.pdf) · 2026-04 · Canadian Centre for Cyber Security · Begin annual progress reporting.
- [ca-3](https://www.cyber.gc.ca/sites/default/files/itsm.40.001-migration-post-quantum-cryptography-government-canada-e.pdf) · 2031 · Canadian Centre for Cyber Security · Complete high-priority systems by year end.
- [ca-4](https://www.cyber.gc.ca/sites/default/files/itsm.40.001-migration-post-quantum-cryptography-government-canada-e.pdf) · 2035 · Canadian Centre for Cyber Security · Complete remaining systems by year end.
- [eu-1](https://digital-strategy.ec.europa.eu/en/policies/post-quantum-cryptography) · 2026 · European Commission / NIS Cooperation Group · Start the transition by year end.
- [eu-2](https://digital-strategy.ec.europa.eu/en/policies/post-quantum-cryptography) · 2030 · European Commission / NIS Cooperation Group · Transition high-risk uses as soon as possible, by year end at the latest.

For updates, keep IDs stable, cite a primary source and include the relevant scope in your pull request.

## Contributing

Run `python3 -m unittest -v` from this directory with Python 3.11 or later.
Use synthetic examples and public sources. Never include credentials, customer data or production logs in issues or pull requests.

[QuantumGenie](https://quantumgenie.ai/) · [CipherScan](https://quantumgenie.ai/#cipherscan) · [MIT license](LICENSE)
