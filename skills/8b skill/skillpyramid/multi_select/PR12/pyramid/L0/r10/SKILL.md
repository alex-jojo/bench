---
name: multi-select-pr12-r10
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

**Supported Rules**  
1. **Check B (Account Ownership)**  
   - **Applicability**: Required if `supplier_tier` is **premium**.  
   - **Evidence**: Trajectory R10 (Step 1): Applied for `supplier_tier = premium` (reward 1).  
   - **Finding**: Consistent if `applicant_entity_id == account_owner_entity_id`.  

2. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Required if `settlement_channel` is **platform**.  
   - **Evidence**: Trajectory R10 (Step 2): Applied for `settlement_channel = platform` (reward 1).  
   - **Finding**: Consistent if `authorized_entity_id == applicant_entity_id` and `signature_verified = true`.  

3. **Check E (Data Processing Terms)**  
   - **Applicability**: Required if `data_access` is **personal**.  
   - **Evidence**: Trajectory R10 (Step 3): Applied for `data_access = personal` (reward 1).  
   - **Finding**: Consistent if `terms_present` includes `purpose_limitation`, `access_control`, and `deletion`.  

4. **Check A (Entity Identity)**  
   - **Applicability**: Required if `supplier_tier` is **premium**.  
   - **Evidence**: Trajectory R10 (Step 4): Applied for `supplier_tier = premium` (reward 1).  
   - **Finding**: Defective if `applicant_name != credential_name` (e.g., mismatched entity identity).  

**Unresolved Cases**  
- **Check C (Direct Settlement Documents)**:  
  - **Possibility**: May apply if `settlement_channel = direct`.  
  - **Evidence**: Not tested in this trajectory (reward 0 for unperformed check).  
  - **Untested**: Requires further data to confirm conditions.  

- **Check F (Onsite Staff Credentials)**:  
  - **Possibility**: May apply if `onsite_service = true`.  
  - **Evidence**: Not tested in this trajectory (reward 0 for unperformed check).  
  - **Untested**: Requires further data to confirm conditions.  

**Procedure for Application**  
1. Inspect checks based on the following conditions:  
   - **Check B**: If `supplier_tier = premium`.  
   - **Check D**: If `settlement_channel = platform`.  
   - **Check E**: If `data_access = personal`.  
   - **Check A**: If `supplier_tier = premium`.  
2. Submit a report with all applicable checks, including findings and evidence IDs.  
3. Use `request_changes` if any applicable check has a defective finding (e.g., Check A mismatch).  

**Citations**  
- Trajectory R10 (Steps 1–5): Demonstrates applicability of Checks B, D, E, and A under the given attributes.  
- Reward 1 for first valid inspections of applicable checks (Steps 1, 2, 3, 4).  
- Final decision `request_changes` due to defective finding in Check A.  

**Notes**  
- A single example (e.g., R10) cannot establish an "always" or "never" rule for untested checks (C, F).  
- The policy is fixed across applications, but conditions for untested checks remain unresolved.
