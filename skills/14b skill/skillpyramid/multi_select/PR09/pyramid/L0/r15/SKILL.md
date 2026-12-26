---
name: multi-select-pr09-r15
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Observed Applicability Rules (Based on Trajectory R15)
1. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is `true`.  
   - **Observation**: In R15, `onsite_service: true` triggered an inspection of Check F, which returned a reward of 1 (indicating applicability).  
   - **Unresolved**: No evidence of inapplicability when `onsite_service: false`.  

2. **Check A (Entity identity)**  
   - **Applicable when**: Always required?  
   - **Observation**: Check A was inspected and rewarded 1 in R15, but no attributes explicitly linked to its applicability (e.g., `supplier_name` matched `credential_name`).  
   - **Unresolved**: Cannot confirm if this is a universal requirement or conditional on other attributes (e.g., `data_access`).  

3. **Check B (Account ownership)**  
   - **Applicable when**: Always required?  
   - **Observation**: Check B was inspected and rewarded 1 in R15, but the finding (`account_owner_mismatch`) does not affect applicability.  
   - **Unresolved**: No attributes (e.g., `supplier_tier`, `settlement_region`) were tied to its applicability.  

#### Untested Possibilities
- **Check C (Direct settlement documents)**: No inspection occurred in R15. Applicability may depend on `settlement_channel: direct` or `settlement_region: domestic`, but this is unconfirmed.  
- **Check D (Platform payment authorization)**: No inspection occurred. May relate to `settlement_channel: platform`, but no evidence.  
- **Check E (Data processing terms)**: No inspection occurred. Could depend on `data_access: personal`, but this is speculative.  

#### Policy Constraints
- Each check depends on **at most two attributes** (e.g., `onsite_service` for Check F).  
- **No attribute** (e.g., `supplier_tier`, `data_access`) was shown to override or negate these rules in R15.  

#### Procedure for Future Applications
1. **Inspect Check F** if `onsite_service: true`.  
2. **Inspect Check A** unconditionally (tentative).  
3. **Inspect Check B** unconditionally (tentative).  
4. **Skip** other checks unless attributes like `settlement_channel` or `data_access` suggest relevance.  
5. **Submit report** with findings and evidence IDs for applicable checks. Use `request_changes` if any finding is defective (e.g., `account_owner_mismatch`).  

#### Notes
- **R15** provides **limited evidence** for universal rules.  
- **Alternative explanations** (e.g., Check A/B being conditional on other attributes) remain plausible.  
- **Further data** is needed to confirm or refute these provisional rules.  

**Cited Trajectory**: R15 (steps 1–4).
