# China Supplier Due-Diligence Checklist & USCC Validator

> **Open-source pre-wire verification toolkit for DTC founders, Amazon FBA sellers, and SMB importers sourcing from China.**  
> Zero dependencies. Primary-source government registry links only.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/Python-3.8%2B-green.svg)](uscc_validator.py)

Most pre-shipment disasters—fake CE/FDA/UL test reports, trading shells masquerading as OEM plants, and Business Email Compromise (BEC) wires to unrelated Hong Kong accounts—happen because buyers rely solely on platform badges or supplier-sent PDFs.

This repository provides:
1. **`uscc_validator.py`** — Offline Python CLI implementing the official **GB 32100-2015** checksum & industrial-cluster decoder for China's 18-digit Unified Social Credit Code (USCC / 统一社会信用代码).
2. **`CHECKLIST.md`** — Printable 15-point pre-wire procurement checklist covering SAMR/GSXT, CNAS lab checks, Hong Kong ICRIS beneficiary alignment, and 3-year judicial screening.
3. **Official Government Registry Reference Table** — Direct links to verify Chinese factories across U.S., EU, Brazil, China, and Hong Kong public databases for free.

---

## Quick Start: Validate a Chinese Business License Offline

```bash
python3 uscc_validator.py 91440300708461136T
```

JSON output for CI / ERP / Notion / n8n pipelines:

```bash
python3 uscc_validator.py 91440300708461136T --json
```

What `uscc_validator.py` catches instantly:
- **Checksum tampering**: Detects altered digits on forged business license PDFs via the official GB 32100-2015 Mod-31 algorithm.
- **Entity class red flags**: Distinguishes Limited Liability Enterprises (`91...`) from Sole Proprietorships (`92...`, 个体工商户), which carry elevated B2B export risk.
- **Manufacturing belt confirmation**: Maps the 6-digit administrative code to real industrial hubs (Shenzhen `4403`, Dongguan `4419`, Suzhou `3205`, Ningbo `3302`, Yiwu `3307`, etc.).

---

## Free Official Government Verification Portals (DIY First)

Before paying anyone, cross-check your supplier against these primary-source portals:

| Verification Target | Official Government / Accreditation Portal | Free Web Tool |
| :--- | :--- | :--- |
| **U.S. FDA Establishment & 510(k)** | `accessdata.fda.gov` / openFDA API | [SinoDossier Free Cert & Recall Check](https://www.sinodossier.com/tools/cert-check) |
| **U.S. CPSC China-Origin Recalls** | `cpsc.gov` / SaferProducts REST API | [SinoDossier Free Cert & Recall Check](https://www.sinodossier.com/tools/cert-check) (300 recent CN recalls) |
| **EU Medical Devices (EUDAMED SRN)** | `ec.europa.eu/tools/eudamed` | [SinoDossier Public Exporter Directory](https://www.sinodossier.com/suppliers) |
| **EU CE Notified Bodies (NANDO)** | `webgate.ec.europa.eu/single-market-compliance-space` | Direct 4-digit NB lookup |
| **EU Safety Gate (Non-Food Recalls)** | `ec.europa.eu/safety-gate-alerts` | Direct EU portal lookup |
| **China CNAS ISO 17025 Lab Scope** | `las.cnas.org.cn` | Verify `CNAS Lxxxx` code on test reports |
| **Mainland China SAMR / GSXT** | `gsxt.gov.cn` | [Free 18-Digit USCC Decoder](https://www.sinodossier.com/tools/uscc-decoder) |
| **Hong Kong Companies Registry** | `icris.cr.gov.hk` | Verify HK PI beneficiary entity |
| **China Court Enforcement / Debtors** | `zxgk.court.gov.cn` | Screen active dishonest debtor orders |

---

## Why Free Overseas Databases Alone Aren't Enough Before Wiring $10k–$200k+

From auditing **4,874 overseas-registered Chinese entities (8,609 official filings)** and **300 recent U.S. CPSC China-origin recalls** (where **114 recalls / 38%** involve lithium/button-battery fire hazards and **104 recalls / 35%** involve toy/choking/tip-over mandatory rule violations), three gaps consistently require Chinese-language primary-source checks:

1. **Altered Lab PDFs**: Valid Shenzhen/Guangzhou lab templates are routinely recycled with edited applicant names or model numbers; only direct verification with the issuing CNAS-accredited lab catches them.
2. **Hong Kong PI Mismatch**: Legitimate factories and shell brokers both request wires to Hong Kong Limited accounts; only cross-matching **HK ICRIS directors** against **Mainland SAMR shareholders** proves legal control.
3. **Domestic Solvency Blind Spots**: A factory can still appear active on US openFDA or EU EUDAMED while facing frozen Chinese bank accounts or active court enforcement in China.

---

## Need Independent Primary-Source Verification Before Wiring?

This toolkit is maintained by [**SinoDossier**](https://www.sinodossier.com/) — an independent, 100% buyer-funded China supplier due-diligence research desk (zero factory commissions, Verify-First $0 upfront traceability screening):

- **Free Tools**: [Cert & CPSC Recall Reality Check](https://www.sinodossier.com/tools/cert-check) · [18-Digit USCC Decoder](https://www.sinodossier.com/tools/uscc-decoder) · [8-Point Pre-Wire Risk Check](https://www.sinodossier.com/tools/supplier-risk-check)
- **Fixed-Fee Services**:
  - [24-Hour China Certificate & CNAS Lab Authenticity Audit ($99)](https://www.sinodossier.com/services/china-certificate-verification)
  - [48–72h Hong Kong Company & Proforma Invoice Beneficiary Verification ($299)](https://www.sinodossier.com/services/hong-kong-company-verification)
  - [48–72h Pre-Payment China Factory Penetration & Legal Dossier ($299)](https://www.sinodossier.com/services/pre-payment-due-diligence)
  - [1-Page Procurement Approval Scope & Fee Sheet (PDF)](https://www.sinodossier.com/downloads/SinoDossier-Scope-and-Fee-Sheet.pdf)

---

## Contributing

PRs adding verified regional industrial-cluster codes, government registry links, or additional pre-shipment compliance checks are welcome. Licensed under [MIT](LICENSE).
