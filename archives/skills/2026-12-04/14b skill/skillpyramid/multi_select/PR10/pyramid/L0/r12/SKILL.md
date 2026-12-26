---
name: multi-select-pr10-r12
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Observed Applicability from Trajectory R12
- **Check A (Entity identity)**:  
  **Applicable** in this case. The finding was "consistent" when the applicant's name matched the credential. However, the public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) do not include entity names, so no direct attribute dependency is confirmed.  
  **Unresolved condition**: Whether this check is always required or tied to an unobserved attribute (e.g., supplier_tier or settlement_channel).

- **Check B (Account ownership)**:  
  **Applicable** when the applicant's entity ID matched the account owner's. The `onsite_service` was `true` in this case, but no direct attribute link is confirmed.  
  **Unresolved condition**: Whether this check is required when `onsite_service` is `true` or always required.

- **Check E (Data processing terms)**:  
  **Applicable** when `data_access` is `personal`. The finding was "consistent" with all required terms present. This aligns with the hypothesis that this check is required when `data_access` is `personal` or `anonymous`.  
  **Evidence**: `data_access: personal` → Check E required.

#### Untested Checks
- **Check C (Direct settlement documents)**:  
  **Untested** in this trajectory. No inspection was performed. Could be required if `settlement_channel` is `direct`, but this remains unconfirmed.

- **Check D (Platform payment authorization)**:  
  **Untested**. The `settlement_channel` was `platform`, but no inspection was performed. Could be required for `platform` settlements.

- **Check F (Onsite staff credentials)**:  
  **Untested**. `onsite_service` was `true`, but no inspection was performed. Could be required when `onsite_service` is `true`.

#### Policy Constraints
- Each check depends on **at most two attributes** (from the five public attributes).  
- **No always/never rules** are established from this single example.  
- **Alternative explanations** must be preserved (e.g., Check A might always apply, or depend on an unobserved attribute like `supplier_tier`).

#### Submission Procedure
1. **Inspect checks A, B, E** if `data_access` is `personal` or `onsite_service` is `true`.  
2. **Inspect checks C, D, F** if `settlement_channel` is `direct` or `platform` and `onsite_service` is `true`.  
3. **Submit report** with findings from all applicable checks. Use `request_changes` if any finding is defective.  

#### Cited Evidence
- Trajectory R12:  
  - Check A: `reward: 1`, `finding: consistent` (step 1).  
  - Check B: `reward: 1`, `finding: consistent` (step 3).  
  - Check E: `reward: 1`, `finding: consistent` (step 2).  

**Note**: This skill is provisional and requires validation with additional trajectories.
