---
name: multi-select-pr12-r04
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

```markdown
# Provisional Skill: Supplier Application Check Applicability Rules

## Supported Rules
1. **Check A (Entity Identity)**  
   - **Applicability**: Always required.  
   - **Observation**: In trajectory R04 (step 4), reward 1 confirmed applicability regardless of attributes.  
   - **Unresolved**: Single example cannot confirm universal applicability, but no evidence contradicts it.

2. **Check B (Account Ownership)**  
   - **Applicability**: Required if `supplier_tier` is "premium".  
   - **Observation**: Trajectory R04 (step 1) applied check B with reward 1 when `supplier_tier` was "premium".  
   - **Untested Possibility**: Could depend on `data_access` (e.g., "personal") or `settlement_region` (e.g., "domestic").  

3. **Check C (Direct Settlement Documents)**  
   - **Applicability**: Required if `settlement_channel` is "direct".  
   - **Observation**: Trajectory R04 (step 2) applied check C with reward 1 when `settlement_channel` was "direct".  
   - **Ruled Out**: Not required if `settlement_channel` is "platform" (check D).

4. **Check D (Platform Payment Authorization)**  
   - **Applicability**: Required if `settlement_channel` is "platform".  
   - **Observation**: Trajectory R04 (step 6) inspected check D but received reward 0, indicating inapplicability when `settlement_channel` is "direct".  
   - **Unresolved**: No evidence for other conditions (e.g., `settlement_region`).

5. **Check E (Data Processing Terms)**  
   - **Applicability**: Required if `data_access` is "personal".  
   - **Observation**: Trajectory R04 (step 3) applied check E with reward 1 when `data_access` was "personal".  
   - **Ruled Out**: Not required if `data_access` is "none" or "anonymous".

6. **Check F (Onsite Staff Credentials)**  
   - **Applicability**: Required if `onsite_service` is `true`.  
   - **Observation**: Trajectory R04 (step 5) inspected check F but received reward 0, indicating inapplicability when `onsite_service` is `false`.  
   - **Unresolved**: No evidence for other conditions (e.g., `supplier_tier`).

## Procedure
1. **Determine Attributes**: Extract `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`, and `settlement_region` from the application.  
2. **Select Applicable Checks**:  
   - Use `settlement_channel` to trigger checks C (direct) or D (platform).  
   - Use `data_access` to trigger check E (personal).  
   - Use `onsite_service` to trigger check F (true).  
   - Always include checks A and B (unless contradicted by evidence).  
3. **Inspect and Submit**:  
   - Inspect applicable checks in any order.  
   - Submit a report with findings and evidence IDs. Use `request_changes` if any finding is defective (e.g., check B's "account_owner_mismatch").  
   - Complete all applicable checks even after defects.  

## Unresolved Cases
- **Check B**: Could depend on `data_access` or `settlement_region`, but no evidence is available.  
- **Check D**: No data confirms applicability beyond `settlement_channel`.  
- **Check F**: No evidence for conditions other than `onsite_service`.  

## Cited Evidence
- **Trajectory R04**:  
  - Step 1: Check B applied (reward 1).  
  - Step 2: Check C applied (reward 1).  
  - Step 3: Check E applied (reward 1).  
  - Step 5: Check F inspected but not applicable (reward 0).  
  - Step 6: Check D inspected but not applicable (reward 0).  
```
