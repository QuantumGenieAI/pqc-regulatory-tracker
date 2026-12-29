# QuantumGenie · PQC Regulatory Tracker

Search machine-readable post-quantum migration milestones by jurisdiction, authority and scope.

## Find a planning milestone

    python3 query.py region=ca
    python3 query.py target=2031
    python3 query.py region=eu target=2030
    python3 query.py region=us status="executive order"

A US executive order, a Singapore CII requirement and a European roadmap have different audiences. Review the scope and follow the source before using an entry. The `status` field says how binding each row is, from executive orders and national security requirements to guidelines, recommendations and policy targets. This directory is not a legal determination. Missing jurisdictions have no coverage here.

Targets preserve the authority's granularity (YYYY or YYYY-MM). A year alone carries no inferred day. For annual reporting the target marks the first cycle. Recheck the original document before relying on dates.

## Data contract

[milestones.json](milestones.json) is a JSON array. Each row has nonempty fields `id`, `region`, `authority`, `scope`, `status`, `target`, `action`, `source`. Filters are case-insensitive exact matches joined with AND. The CLI prints JSON, including an empty array for no matches. An invalid filter returns exit code 2.

## Entries

61 milestones across 13 jurisdictions. Last reviewed 18 December 2026. The India entries and the CNSA 2.0 FAQ entries were reviewed on 29 December 2026.

### United States (`region=us`)

- [us-11](https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF) · 2025 · NSA (CNSA 2.0) · national security requirement · Support and prefer CNSA 2.0 for software and firmware signing, web browsers and servers, and cloud services.
- [us-12](https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF) · 2026 · NSA (CNSA 2.0) · national security requirement · Support and prefer CNSA 2.0 in traditional networking equipment such as VPNs and routers.
- [us-14](https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF) · 2027 · NSA (CNSA 2.0) · national security requirement · Support and prefer CNSA 2.0 in operating systems.
- [us-13](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF) · 2027-01 · NSA (CNSA 2.0 FAQ, citing CNSSP 15) · national security requirement · Require CNSA 2.0 algorithms in all new acquisitions from 1 January 2027.
- [us-15](https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF) · 2030 · NSA (CNSA 2.0) · national security requirement · Use CNSA 2.0 exclusively for software and firmware signing and in traditional networking equipment; niche equipment supports and prefers it.
- [us-9](https://csrc.nist.gov/pubs/ir/8547/final) · 2030 · NIST (IR 8547) · standards transition · Deprecate quantum-vulnerable public-key algorithms (RSA, ECDSA, EdDSA, DH, ECDH, MQV) after 2030.
- [us-2](https://www.govinfo.gov/content/pkg/DCPD-202500669/pdf/DCPD-202500669.pdf) · 2030-01 · White House (EO 14306) · executive order · Support TLS 1.3 or a successor protocol no later than 2 January 2030.
- [us-16](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF) · 2030-12 · NSA (CNSA 2.0 FAQ, citing CNSSP 15) · national security requirement · Phase out equipment and services that cannot support CNSA 2.0 by 31 December 2030.
- [us-3](https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks) · 2030-12 · White House (EO 14412) · executive order · Use post-quantum cryptography for key establishment by 31 December 2030.
- [us-5](https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks) · 2030-12 · White House (EO 14412) · executive order (rulemaking pending) · Comply with FIPS, including the post-quantum standards, by 31 December 2030.
- [us-6](https://www.whitehouse.gov/wp-content/uploads/2026/06/M-26-15-Execution-of-the-Migration-to-Post-Quantum-Cryptography.pdf) · 2030-12 · OMB (M-26-15) · federal policy · Complete prioritised migration of key establishment, mitigating as much quantum risk as feasible by 31 December 2030.
- [us-7](https://www.whitehouse.gov/wp-content/uploads/2026/06/M-26-15-Execution-of-the-Migration-to-Post-Quantum-Cryptography.pdf) · 2031 · OMB (M-26-15) · federal policy · Migrate digital signatures for the prioritised systems (phase 4).
- [us-17](https://media.defense.gov/2022/Sep/07/2003071836/-1/-1/0/CSI_CNSA_2.0__FAQ_v2.2.PDF) · 2031-12 · NSA (CNSA 2.0 FAQ, citing CNSSP 15) · national security requirement · Use CNSA 2.0 algorithms as mandated by 31 December 2031.
- [us-4](https://www.federalregister.gov/documents/2026/06/25/2026-12909/securing-the-nation-against-advanced-cryptographic-attacks) · 2031-12 · White House (EO 14412) · executive order · Use post-quantum cryptography for digital signatures by 31 December 2031.
- [us-18](https://media.defense.gov/2025/May/30/2003728741/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS.PDF) · 2033 · NSA (CNSA 2.0) · national security requirement · Use CNSA 2.0 exclusively in web browsers and servers, cloud services, operating systems and niche equipment; update or replace custom and legacy applications.
- [us-1](https://bidenwhitehouse.archives.gov/briefing-room/statements-releases/2022/05/04/national-security-memorandum-on-promoting-united-states-leadership-in-quantum-computing-while-mitigating-risks-to-vulnerable-cryptographic-systems/) · 2035 · White House (NSM-10) · presidential memorandum · Mitigate as much quantum risk as is feasible by 2035.
- [us-10](https://csrc.nist.gov/pubs/ir/8547/final) · 2035 · NIST (IR 8547) · standards transition · Disallow quantum-vulnerable public-key algorithms under NIST standards after 2035.
- [us-8](https://www.whitehouse.gov/wp-content/uploads/2026/06/M-26-15-Execution-of-the-Migration-to-Post-Quantum-Cryptography.pdf) · 2035 · OMB (M-26-15) · federal policy · Complete migration of the remaining systems (phase 5).

### European Union (`region=eu`)

- [eu-1](https://digital-strategy.ec.europa.eu/en/policies/post-quantum-cryptography) · 2026 · European Commission / NIS Cooperation Group · coordinated roadmap · Start the transition by year end.
- [eu-2](https://digital-strategy.ec.europa.eu/en/policies/post-quantum-cryptography) · 2030 · European Commission / NIS Cooperation Group · coordinated roadmap · Transition high-risk uses as soon as possible, by year end at the latest.
- [eu-4](https://digital-strategy.ec.europa.eu/en/library/coordinated-implementation-roadmap-transition-post-quantum-cryptography) · 2030 · European Commission / NIS Cooperation Group · coordinated roadmap · Enable quantum-safe software and firmware upgrades by default.
- [eu-3](https://digital-strategy.ec.europa.eu/en/library/coordinated-implementation-roadmap-transition-post-quantum-cryptography) · 2035 · European Commission / NIS Cooperation Group · coordinated roadmap · Complete the transition for medium-risk use cases and for low-risk use cases as far as feasible.

### United Kingdom (`region=uk`)

- [uk-1](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines) · 2028 · UK NCSC · guidance · Define objectives, complete discovery and plan migration.
- [uk-2](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines) · 2031 · UK NCSC · guidance · Complete priority migrations and refine the remaining plan.
- [uk-3](https://www.ncsc.gov.uk/guidance/pqc-migration-timelines) · 2035 · UK NCSC · guidance · Complete the transition across systems and services.

### Canada (`region=ca`)

- [ca-1](https://www.cyber.gc.ca/sites/default/files/itsm.40.001-migration-post-quantum-cryptography-government-canada-e.pdf) · 2026-04 · Canadian Centre for Cyber Security · government roadmap · Prepare the first departmental migration plan.
- [ca-2](https://www.cyber.gc.ca/sites/default/files/itsm.40.001-migration-post-quantum-cryptography-government-canada-e.pdf) · 2026-04 · Canadian Centre for Cyber Security · government roadmap · Begin annual progress reporting.
- [ca-3](https://www.cyber.gc.ca/sites/default/files/itsm.40.001-migration-post-quantum-cryptography-government-canada-e.pdf) · 2031 · Canadian Centre for Cyber Security · government roadmap · Complete high-priority systems by year end.
- [ca-4](https://www.cyber.gc.ca/sites/default/files/itsm.40.001-migration-post-quantum-cryptography-government-canada-e.pdf) · 2035 · Canadian Centre for Cyber Security · government roadmap · Complete remaining systems by year end.

### Germany (`region=de`)

- [de-1](https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Krypto/Leitlinie-Umstellung-PQC.pdf?__blob=publicationFile&v=3) · 2026 · BMDS, BMI and BSI (national guideline) · national guideline (recommendation) · Complete preparation and planning (PQC readiness) and an initial cryptographic inventory.
- [de-2](https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Krypto/Leitlinie-Umstellung-PQC.pdf?__blob=publicationFile&v=3) · 2030 · BMDS, BMI and BSI (national guideline) · national guideline (recommendation) · Make high-risk use cases quantum-safe.
- [de-4](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Publications/TechGuidelines/TG02102/BSI-TR-02102-1.pdf?__blob=publicationFile) · 2030 · BSI (TR-02102-1, version 2026-01) · technical guideline · Switch to quantum-safe methods by end 2030.
- [de-5](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Publications/TechGuidelines/TG02102/BSI-TR-02102-1.pdf?__blob=publicationFile) · 2031 · BSI (TR-02102-1, version 2026-01) · technical guideline · Use classical key agreement and encryption alone only until end 2031; afterwards only in hybrid form with a post-quantum KEM.
- [de-3](https://www.bsi.bund.de/SharedDocs/Downloads/DE/BSI/Krypto/Leitlinie-Umstellung-PQC.pdf?__blob=publicationFile&v=3) · 2035 · BMDS, BMI and BSI (national guideline) · national guideline (recommendation) · Make medium-risk use cases quantum-safe and complete migration for nearly all systems.
- [de-6](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/Publications/TechGuidelines/TG02102/BSI-TR-02102-1.pdf?__blob=publicationFile) · 2035 · BSI (TR-02102-1, version 2026-01) · technical guideline · Expect classical signature schemes to be recommended only until end 2035.

### France (`region=fr`)

- [fr-1](https://cyber.gouv.fr/actualites/avis-de-lanssi-sur-avancees-permises-par-lia-et-leur-impact-sur-la-cryptographie/) · 2027 · ANSSI · certification requirement (announced) · Account for the quantum threat in qualification requirements.
- [fr-2](https://cyber.gouv.fr/actualites/avis-de-lanssi-sur-avancees-permises-par-lia-et-leur-impact-sur-la-cryptographie/) · 2028 · ANSSI · certification requirement (announced) · Account for the quantum threat in qualification requirements.
- [fr-3](https://cyber.gouv.fr/actualites/avis-de-lanssi-sur-avancees-permises-par-lia-et-leur-impact-sur-la-cryptographie/) · 2030 · ANSSI · agency recommendation · Migrate sensitive systems to post-quantum cryptography and stop deploying products without it after end 2030.

### Netherlands (`region=nl`)

- [nl-1](https://zoek.officielebekendmakingen.nl/blg-1279064.pdf) · 2026 · Dutch central government (Rijksbrede Quantumstrategie) · government policy target · Include quantum risk in risk management and adopt a cryptography policy.
- [nl-2](https://zoek.officielebekendmakingen.nl/blg-1279064.pdf) · 2027 · Dutch central government (Rijksbrede Quantumstrategie) · government policy target · Draft a PQC migration plan and prepare or run pilots.
- [nl-3](https://zoek.officielebekendmakingen.nl/blg-1279064.pdf) · 2028 · Dutch central government (Rijksbrede Quantumstrategie) · government policy target · Set quantum-safe cryptography requirements in procurement.
- [nl-4](https://zoek.officielebekendmakingen.nl/blg-1279064.pdf) · 2030 · Dutch central government (Rijksbrede Quantumstrategie) · government policy target · Complete migration of high-risk use cases; software and firmware use quantum-safe cryptography by default.
- [nl-5](https://zoek.officielebekendmakingen.nl/blg-1279064.pdf) · 2035 · Dutch central government (Rijksbrede Quantumstrategie) · government policy target · Complete migration of medium-risk use cases and of low-risk use cases as far as possible.

### Denmark (`region=dk`)

- [dk-1](https://kvantesikker.dk/wp-content/uploads/2026/09/National_Roadmap_for_the_Transition_to_Post-Quantum_Cryptography.pdf) · 2029 · Danish national roadmap (kvantesikker.dk, with the Danish Defence Intelligence Service) · national roadmap (recommendation) · Fully migrate high-priority systems by end 2029.
- [dk-2](https://kvantesikker.dk/wp-content/uploads/2026/09/National_Roadmap_for_the_Transition_to_Post-Quantum_Cryptography.pdf) · 2034 · Danish national roadmap (kvantesikker.dk, with the Danish Defence Intelligence Service) · national roadmap (recommendation) · Fully migrate all systems.

### Singapore (`region=sg`)

- [sg-4](https://www.csa.gov.sg/alerts-and-advisories/advisories/advisory-on-quantum-safe-migration-for-organisations/) · 2027 · Cyber Security Agency of Singapore (advisory) · advisory · Aim to have a migration plan in place by end 2027.
- [sg-1](https://isomer-user-content.by.gov.sg/36/350e4bd5-fa25-4609-8e78-5e159d9da245/CSA%27s%20Quantum-Safe%20Handbook%20V1%20Dtd%2016%20Jul%2026.pdf) · 2027-03 · Cyber Security Agency of Singapore (Quantum-Safe Handbook V1) · regulator requirement (non-statutory) · Submit a quantum-safe migration plan to CSA by 31 March 2027.
- [sg-2](https://isomer-user-content.by.gov.sg/36/350e4bd5-fa25-4609-8e78-5e159d9da245/CSA%27s%20Quantum-Safe%20Handbook%20V1%20Dtd%2016%20Jul%2026.pdf) · 2028-01 · Cyber Security Agency of Singapore (Quantum-Safe Handbook V1) · regulator guidance · From 1 January 2028, new CII systems should support quantum-safe algorithms or be ready for them.
- [sg-3](https://isomer-user-content.by.gov.sg/36/350e4bd5-fa25-4609-8e78-5e159d9da245/CSA%27s%20Quantum-Safe%20Handbook%20V1%20Dtd%2016%20Jul%2026.pdf) · 2031-12 · Cyber Security Agency of Singapore (Quantum-Safe Handbook V1) · regulator requirement (non-statutory) · Complete quantum-safe migration across CII systems by 31 December 2031.
- [sg-5](https://www.csa.gov.sg/alerts-and-advisories/advisories/advisory-on-quantum-safe-migration-for-organisations/) · 2035 · Cyber Security Agency of Singapore (advisory) · advisory · Aim to complete migration by 2035.

### Australia (`region=au`)

- [au-1](https://www.cyber.gov.au/business-government/secure-design/planning-for-post-quantum-cryptography) · 2026 · Australian Signals Directorate · guidance · Have a refined plan for the transition to PQC by end 2026.
- [au-2](https://www.cyber.gov.au/business-government/secure-design/planning-for-post-quantum-cryptography) · 2028 · Australian Signals Directorate · guidance · Start the transition, beginning with critical systems and data, by end 2028.
- [au-3](https://www.cyber.gov.au/business-government/secure-design/planning-for-post-quantum-cryptography) · 2030 · Australian Signals Directorate (ISM) · guidance · Cease using traditional asymmetric cryptography (RSA, DH, ECDH, ECDSA) and complete the transition by end 2030.

### Japan (`region=jp`)

- [jp-1](https://www.cyber.go.jp/pdf/press/20251120_PQC_chukantorimatome.pdf) · 2035 · Cabinet Secretariat, National Cyber Office (interim report) · government target · Migrate to post-quantum cryptography, in principle, with 2035 as the target.

### Hong Kong (`region=hk`)

- [hk-1](https://brdr.hkma.gov.hk/eng/doc-ldg/docId/getPdf/20260727-1-EN/20260727-1-EN.pdf) · 2030 · Hong Kong Monetary Authority (circular) · sector target · Reach full sectoral quantum readiness on the HKMA preparedness index by 2030.

### India (`region=in`)

- [in-1](https://www.dst.gov.in/static/uploads/2026/07/dba5f97fa8f4c8db5ef668306548a470.pdf) · 2027 · Department of Science and Technology (National Quantum Mission task force report) · recommendation · Critical information infrastructure: have the foundations for post-quantum migration in place by 2027.
- [in-2](https://www.dst.gov.in/static/uploads/2026/07/dba5f97fa8f4c8db5ef668306548a470.pdf) · 2028 · Department of Science and Technology (National Quantum Mission task force report) · recommendation · Critical information infrastructure: migrate high-priority systems by 2028.
- [in-3](https://www.dst.gov.in/static/uploads/2026/07/dba5f97fa8f4c8db5ef668306548a470.pdf) · 2028 · Department of Science and Technology (National Quantum Mission task force report) · recommendation · Other enterprises: have the foundations for post-quantum migration in place by 2028.
- [in-4](https://www.dst.gov.in/static/uploads/2026/07/dba5f97fa8f4c8db5ef668306548a470.pdf) · 2029 · Department of Science and Technology (National Quantum Mission task force report) · recommendation · Critical information infrastructure: complete post-quantum adoption by 2029.
- [in-5](https://www.dst.gov.in/static/uploads/2026/07/dba5f97fa8f4c8db5ef668306548a470.pdf) · 2030 · Department of Science and Technology (National Quantum Mission task force report) · recommendation · Other enterprises: migrate high-priority systems by 2030.
- [in-6](https://www.dst.gov.in/static/uploads/2026/07/dba5f97fa8f4c8db5ef668306548a470.pdf) · 2033 · Department of Science and Technology (National Quantum Mission task force report) · recommendation · Other enterprises: complete post-quantum adoption by 2033.

## Reviewed, no dated milestone

These sources were checked on 18 December 2026 and set no public deadline, so they have no rows:

- **United Arab Emirates, Central Bank (CBUAE) and UAE Cyber Security Council** (11 December 2026): financial-sector PQC readiness initiative; phase 1 is a cryptographic inventory and risk assessment. [Press release](https://centralbank.ae/en/news-and-publications/news-and-insights/press-release/cbuae-and-uae-cyber-security-council-strengthen-financial-sector-readiness-for-post-quantum-cryptography/)
- **United Arab Emirates, National Encryption Policy** (approved November 2025): requires government entities to have approved transition plans; no public deadline found in the official announcement. [Announcement](https://www.wam.ae/en/article/15w563h-uae-announces-approval-national-encryption-policy)
- **Singapore, Monetary Authority of Singapore** (February 2024): advisory on quantum risk. [Circular](https://www.mas.gov.sg/-/media/mas-media-library/regulation/circulars/trpd/mas-quantum-advisory/mas-quantum-advisory.pdf)
- **Saudi Arabia, National Cybersecurity Authority** (NCS-2:2025): requires post-quantum algorithms alongside classical ones; no transition date. [Standards list](https://nca.gov.sa/en/regulatory-documents/frameworks-and-standard-list/ncs/)
- **New Zealand, NZISM** (v3.9): no post-quantum cryptographic systems approved yet. [NZISM](https://nzism.gcsb.govt.nz/ism-document/pdf/Section/12224)
- **G7 Cyber Expert Group** (January 2026): states that it does not set guidance or regulatory expectations. [Statement](https://home.treasury.gov/system/files/136/G7-CEG-Quantum-Roadmap.pdf)

Reported dates for India's RBI committee and for South Korea could not be confirmed from primary sources and are not included.

For updates, keep IDs stable, cite a primary source and include the relevant scope in your pull request.

## Contributing

Run `python3 -m unittest -v` from this directory with Python 3.11 or later.
Use synthetic examples and public sources. Never include credentials, customer data or production logs in issues or pull requests.

[QuantumGenie](https://quantumgenie.ai/) · [CipherScan](https://quantumgenie.ai/#cipherscan) · [MIT license](LICENSE)
