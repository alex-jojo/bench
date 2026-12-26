---
name: multi-select-pr11-r14
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Applicability Rules for Checks (Based on Trajectory R14):**

1. **Check A (Entity Identity)**  
   - **Applicable**: Always required.  
   - **Observation**: Applied in R14 (reward=1), with consistent findings. No attributes directly tied to this check in the policy, but it was inspected regardless of the application’s attributes.  
   - **Unresolved**: No evidence of conditional applicability; assumes universal requirement.

2. **Check B (Account Ownership)**  
   - **Applicable**: When `settlement_region` is **overseas**.  
   - **Observation**: Applied in R14 (reward=1) for an overseas settlement. The check failed due to a mismatch, but applicability was confirmed.  
   - **Unresolved**: No evidence for other settlement_region values (e.g., domestic).

3. **Check C (Direct Settlement Documents)**  
   - **Unresolved**: Not inspected in R14. No data to infer conditions.  
   - **Hypothesis**: May apply when `settlement_channel` is **direct** (as in the name), but untested.

4. **Check D (Platform Payment Authorization)**  
   - **Not Applicable**: When `settlement_channel` is **platform**.  
   - **Observation**: Inspected in R14 (reward=0), with consistent findings. The check was inapplicable under platform settlement.  
   - **Hypothesis**: Required when `settlement_channel` is **direct**.

5. **Check E (Data Processing Terms)**  
   - **Applicable**: When `data_access` is **anonymous** or **personal** (i.e., not **none**).  
   - **Observation**: Applied in R14 (reward=1) for `data_access=anonymous`. Terms were consistent.  
   - **Unresolved**: No data for `data_access=none`.

6. **Check F (Onsite Staff Credentials)**  
   - **Unresolved**: Not inspected in R14.  
   - **Hypothesis**: May apply when `onsite_service` is **true**, but untested.

---

### Procedure for Applying Rules and Submitting Reports

1. **Inspect Checks Based on Attributes**:  
   - For each check, determine applicability using the inferred rules.  
   - Example:  
     - If `settlement_region=overseas`, inspect **Check B**.  
     - If `data_access=anonymous`, inspect **Check E**.  
     - If `settlement_channel=direct`, inspect **Check D**.  

2. **Record Findings and Evidence IDs**:  
   - Use `inspect(application_id, check_id)` for each applicable check.  
   - Store `finding` and `evidence_id` from the response.  

3. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - If any finding is defective (e.g., `account_owner_mismatch`), set `decision=request_changes`.  
   - Example from R14:  
     ```json
     {
       "checks": [
         {"check_id": "A", "finding": "consistent", "evidence_id": "V3"},
         {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V1"},
         {"check_id": "E", "finding": "consistent", "evidence_id": "V2"}
       ],
       "decision": "request_changes"
     }
     ```

4. **Handle Unresolved Cases**:  
   - For untested conditions (e.g., `settlement_channel=direct`, `onsite_service=true`), defer to further inspections or document as unresolved.  

---

### Key Notes
- **Unproven Assumptions**:  
  - Check A’s universality and Check F’s dependency on `onsite_service` require validation.  
  - Check C’s applicability under `settlement_channel=direct` is untested.  
- **Evidence**:  
  - R14 confirms checks for `overseas` and `anonymous` data access.  
  - R14’s `settlement_channel=platform` excludes Check D.  

**Cite**: Trajectory R14 (steps 1–5) for observed conditions and rewards.
