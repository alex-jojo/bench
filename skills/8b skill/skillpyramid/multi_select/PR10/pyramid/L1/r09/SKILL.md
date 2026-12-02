---
name: multi-select-pr10-r09
description: |
  Supplier application review with direct settlement document verification
---

### Supplier Application Review with Direct Settlement Document Verification

**Rules for Check Applicability:**
- **Check A (Entity identity):** Always applicable. Inspect without attribute dependency.
- **Check B (Account ownership):** Applicable if `supplier_tier == "premium"`.
- **Check C (Direct settlement documents):** [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: direct settlement document verification]
- **Check D (Platform payment authorization):** Applicable if `settlement_channel == "platform"`.
- **Check E (Data processing terms):** Applicable if `data_access == "personal"` and `supplier_tier == "premium"`.
- **Check F (Onsite staff credentials):** Applicable if `onsite_service == "true"`.

**Procedure for New Applications:**
1. **Check A:** Always inspect entity identity.
2. **Check B:** Inspect account ownership if supplier tier is premium.
3. **Check C:** [reuse skill: check-direct-settlement-documents | when: settlement_channel == "direct" | provides: direct settlement document verification]
4. **Check D:** Inspect platform authorization if channel is platform.
5. **Check E:** Validate data processing terms for personal data and premium tier.
6. **Check F:** Confirm onsite credentials if service is on-site.
7. Submit report with findings and decision (`approve` if all applicable checks pass, `request_changes` otherwise).

**Citations:**
- Observations from trajectory R09 confirm attribute dependencies for B, E, F, D, and C.
- Check A's always-applicable nature is preserved without attribute constraints.
