---
name: multi-select-pr11-r09
description: |
  Provisional Skill for Supplier Application Review with Applicability Reuse
---

### Provisional Skill for Supplier Application Review with Applicability Reuse

#### **Procedure for New Applications**
1. **Determine Applicability**: Use [reuse skill: check-applicability-attribute-combinations | when: determining check applicability | provides: attribute-based applicability decisions] to evaluate which checks (A-F) are applicable based on the application's attributes.
2. **Inspect Mandatory Checks**: Always include **A** (Entity Identity) as it is universally applicable.
3. **Conditional Checks**: 
   - Include **B** (Account Ownership) if `supplier_tier` is "premium".
   - Include **D** (Platform Payment Authorization) if `settlement_channel` is "platform".
   - Include **E** (Data Processing Terms) if `data_access` is "anonymous" or "personal".
   - Include **C** (Direct Settlement Documents) if `settlement_channel` is "direct".
   - Include **F** (Onsite Staff Credentials) if `onsite_service` is true.
4. **Exclude Unresolved Checks**: **C** and **F** require additional data for rule confirmation.
5. **Submit Report**: Use findings and evidence IDs from successful inspections. If any check has a defective finding, use `request_changes`; otherwise, `approve`.

#### **Key Constraints**
- **No Overlap**: Checks are independent; no attribute combinations are enforced beyond the shared skill's rules.
- **Zero Reward Interpretation**: A zero reward on first inspection indicates inapplicability (e.g., **D** for "direct" settlements).
- **Untested Possibilities**: Rules for **C** and **F** remain unresolved without further data.

#### **Citations**
- **Applicability Logic**: Based on [reuse skill: check-applicability-attribute-combinations | when: attribute-based applicability checks | provides: reward status (1/0) for checks A-F].
- **Check B Applicability**: Confirmed by shared skill's logic for `supplier_tier == "premium"`.
- **Check D Inapplicability**: Confirmed by shared skill's logic for `settlement_channel == "direct"`.
- **Check E Applicability**: Confirmed by shared skill's logic for `data_access == "anonymous"` or `data_access == "personal"`.
