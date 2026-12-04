---
name: multi-select-pr10-r15
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### Observed Applicability Rules
Based on the single trajectory (R15), the following checks were applied and found applicable:

1. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Observation**: In R15, `onsite_service: true` triggered Check F. The facts confirmed the staff's employer and credential validity.

2. **Check D (Platform Payment Authorization)**  
   - **Applicable when**: `settlement_channel` is **platform**.  
   - **Observation**: In R15, `settlement_channel: platform` required Check D. The authorization entity and signature verification were confirmed.

#### Unresolved Conditions
The following checks were applied in R15 but their applicability conditions remain unresolved due to insufficient data (only one trajectory provided):

- **Check A (Entity Identity)**  
  - **Observation**: Applied in R15 (`applicant_name` matched `credential_name`).  
  - **Unresolved**: No clear attribute dependency (e.g., `supplier_tier`, `data_access`) was tested. Could be required universally or under untested conditions.

- **Check B (Account Ownership)**  
  - **Observation**: Applied in R15 (`applicant_entity_id` matched `account_owner_entity_id`).  
  - **Unresolved**: No attribute dependency (e.g., `supplier_tier`, `settlement_region`) was tested. Could be required universally or under untested conditions.

- **Check C (Direct Settlement Documents)**  
  - **Unresolved**: Not tested in R15. Likely required when `settlement_channel` is **direct**, but this remains unconfirmed.

- **Check E (Data Processing Terms)**  
  - **Unresolved**: Not tested in R15. May depend on `data_access` (e.g., required for `personal` access), but this is speculative.

#### Untested Possibilities vs. Ruled-Out Cases
- **Untested**:  
  - All checks except F and D (based on R15's attributes) lack sufficient data to confirm or reject their applicability rules.  
  - For example, Check A might be required only when `data_access` is **personal** (not tested here).  

- **Ruled Out**:  
  - No evidence in R15 suggests that checks are conditionally excluded (e.g., `supplier_tier: premium` does not negate any check).  

#### Procedure for Future Applications
1. **Apply Rules from R15**:  
   - If `onsite_service: true`, include **Check F**.  
   - If `settlement_channel: platform`, include **Check D**.  

2. **Handle Unresolved Checks**:  
   - For **Check A, B, C, E**, inspect them **only if** their attributes align with potential dependencies (e.g., `data_access: personal` for E, `settlement_channel: direct` for C).  
   - Do not assume universal applicability; these checks may be optional or context-dependent.  

3. **Submission**:  
   - Include only checks with confirmed applicability (e.g., F and D in R15).  
   - If any applicable check has a **defective finding**, submit `request_changes`. Otherwise, approve.  

#### Limitations
- **Single Trajectory Constraint**: No general rules can be inferred for A, B, C, E. These checks may require additional data to define their conditions.  
- **No Counterexamples**: The absence of failures in R15 does not confirm or refute other scenarios.  

**Cite**: Trajectory R15 (steps 1–5).
