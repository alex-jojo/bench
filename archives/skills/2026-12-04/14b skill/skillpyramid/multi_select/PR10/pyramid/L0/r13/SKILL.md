---
name: multi-select-pr10-r13
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Observed Applicability Rules (from R13)
1. **Check A (Entity Identity)**  
   - **Applicable when**: The applicant's name matches the credential name (observed in R13 with `supplier_name: "S1"` and `credential_name: "S1"`).  
   - **Attributes involved**: Possibly `supplier_name` (not explicitly defined in public attributes) or other identity-related fields.  
   - **Unresolved**: No rule inferred (single example cannot confirm always/never).  

2. **Check B (Account Ownership)**  
   - **Applicable when**: The applicant's entity ID matches the account owner's entity ID (observed in R13 with `applicant_entity_id: "U1"` and `account_owner_entity_id: "U1"`).  
   - **Attributes involved**: Likely `supplier_tier` (standard in R13) or other account-related fields.  
   - **Unresolved**: No rule inferred (single example cannot confirm always/never).  

3. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access` is **personal** (observed in R13 with `data_access: "personal"` and all required terms present).  
   - **Attributes involved**: `data_access` (explicitly defined).  
   - **Unresolved**: Cannot confirm if `data_access: "anonymous"` or `"none"` would rule this out (no counterexamples).  

#### Untested Possibilities
- **Checks C, D, F**: Not inspected in R13. Their applicability depends on attributes like `settlement_region` (overseas in R13), `settlement_channel` (direct in R13), or `onsite_service` (true in R13), but no evidence is available.  
- **No rule for**: Any check being required based on combinations of attributes (e.g., `data_access` + `settlement_region`).  

#### Procedure for Future Applications
1. **Inspect checks A, B, E** if the application has:  
   - `data_access: "personal"` (for E).  
   - No explicit rule for A/B, so inspect them as part of standard review.  
2. **Inspect C, D, F** only if attributes like `settlement_region: "overseas"` or `onsite_service: true` are present (based on R13’s untested context).  
3. **Submit report** with findings for all applicable checks. Use `request_changes` if any finding is defective (e.g., inconsistent names, missing terms).  

#### Notes
- **R13’s attributes** (`overseas`, `direct`, `personal`, `onsite: true`, `standard`) do not rule out any checks but confirm applicability for A, B, and E.  
- **No definitive rules** derived from one example; further data is needed to distinguish always/never conditions.  

Cite: Trajectory R13 (steps 1–4), reward 1 for A, B, E.
