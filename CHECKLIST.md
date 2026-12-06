# China Supplier Pre-Wire Due-Diligence Checklist (Printable / Team Template)

Use this checklist before wiring any 30% deposit or 70% balance to a Chinese manufacturer or Hong Kong intermediary.

## Phase 1 — Legal Entity & License Verification
- [ ] Obtained full-color photo/scan of the supplier's Chinese Business License (营业执照) showing the **18-digit USCC** (统一社会信用代码).
- [ ] Validated the 18-digit USCC checksum (`python3 uscc_validator.py <USCC>` or [Free Online USCC Decoder](https://www.sinodossier.com/tools/uscc-decoder)).
- [ ] Confirmed prefix starts with **`91`** (Limited Liability Company) rather than **`92`** (Sole Proprietorship / 个体工商户).
- [ ] Checked Chinese SAMR / GSXT (`gsxt.gov.cn`): company status is **Active (存续 / 在营)** with zero Abnormal Operations (经营异常) flags.
- [ ] Verified Chinese Business Scope (经营范围) explicitly includes **manufacturing / production (生产 / 制造 / 加工)** — not only wholesale/trading (销售 / 贸易 / 进出口).

## Phase 2 — Certificate & Lab Authenticity (CE / FDA / FCC / UL / RoHS / UN38.3)
- [ ] Cross-checked supplier name, FDA Establishment #, FDA 510(k) K-number, or EU EUDAMED SRN against official overseas registries ([Free Registry & CPSC Recall Check](https://www.sinodossier.com/tools/cert-check)).
- [ ] Verified U.S. CPSC (`cpsc.gov`) & EU Safety Gate (`ec.europa.eu/safety-gate-alerts`) for prior recalls involving the supplier or exact product category.
- [ ] Verified the issuing lab's **CNAS Lxxxx** accreditation code on `las.cnas.org.cn` covers the exact cited safety standard.
- [ ] Confirmed the test report **serial number, applicant name, and model number** directly with the issuing lab (do not rely on visual PDF inspection alone).

## Phase 3 — Proforma Invoice (PI) & Hong Kong Bank Account Alignment
- [ ] Verified whether the PI bank beneficiary name matches the mainland factory's official English/Chinese corporate name.
- [ ] If the PI requests payment to a **Hong Kong Limited** account: verified active Hong Kong Companies Registry (ICRIS) & Business Registration (BRN) status.
- [ ] Confirmed shared natural-person directors/shareholders between the Hong Kong entity and mainland SAMR equity tree (or obtained a stamped Tri-Party Authorization Letter signed by both legal representatives).
- [ ] Voice/video-verified any last-minute bank account change to prevent Business Email Compromise (BEC) wire fraud.

## Phase 4 — Financial & Judicial Risk Screening
- [ ] Screened 3-year Chinese civil/commercial litigation records (China Judgments Online) for quality disputes, unpaid suppliers, or labor freezes.
- [ ] Checked China Supreme People's Court enforcement portal (`zxgk.court.gov.cn`) for active Dishonest Judgment Debtor (失信被执行人) or High-Consumption Restriction orders.

---

Need an independent, timestamped Chinese-language primary-source verification report before wiring?
- **24-Hour Certificate & CNAS Lab Authenticity Audit ($99)**: https://www.sinodossier.com/services/china-certificate-verification
- **48–72 Hour Hong Kong Company & PI Beneficiary Verification ($299)**: https://www.sinodossier.com/services/hong-kong-company-verification
- **48–72 Hour Pre-Payment China Factory Penetration Dossier ($299)**: https://www.sinodossier.com/services/pre-payment-due-diligence
