---
name: multi-select-pr09-r14
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

**Applicable Checks and Conditions:**

1. **Check B (Account Ownership):**  
   - **Applies when** `supplier_tier` is **premium**.  
   - **Evidence:** In the trajectory, `supplier_tier` was "premium" and the check was applied (reward 1). The entity IDs matched, confirming consistency.  

2. **Check F (Onsite Staff Credentials):**  
   - **Applies when** `onsite_service` is **true**.  
   - **Evidence:** The supplier had `onsite_service` set to `true`, and the check was applied (reward 1). The employer entity ID matched, confirming consistency.  

3. **Check E (Data Processing Terms):**  
   - **Applies when** `data_access` is **personal**.  
   - **Evidence:** The supplier had `data_access` set to "personal", and the check was applied (reward 1). The terms included purpose limitation, access control, and deletion.  

4. **Check A (Entity Identity):**  
   - **Applies when** `supplier_tier` is **premium**.  
   - **Evidence:** The supplier had `supplier_tier` set to "premium", and the check was applied (reward 1). The finding was a mismatch between applicant name ("S1") and credential name ("S2").  

5. **Check D (Platform Payment Authorization):**  
   - **Does not apply** when `settlement_channel` is **direct**.  
   - **Evidence:** The supplier had `settlement_channel` as "direct", and the check was not applied (reward 0). The check is only required when the channel is "platform".  

6. **Check C (Direct Settlement Documents):**  
   - **Does not apply** when `settlement_region` is **overseas**.  
   - **Evidence:** The supplier had `settlement_region` as "overseas", and the check was not applied (reward 0). The check is only required when the region is "domestic".  

---

### Unresolved Possibilities:  
- **Check C (Direct Settlement Documents):**  
  - **Untested possibility:** The check might apply when `settlement_channel` is "direct" and `settlement_region` is "domestic".  
  - **Ruled out by evidence:** In this case, `settlement_region` was "overseas", and the check was not applied.  

- **Check B (Account Ownership):**  
  - **Untested possibility:** The check might apply when `supplier_tier` is "standard".  
  - **Ruled out by evidence:** The check was applied only when `supplier_tier` was "premium", and no evidence exists for "standard".  

---

### Final Report Procedure:  
For a new application, inspect all checks based on the following rules:  
- **Check B:** If `supplier_tier` is "premium".  
- **Check F:** If `onsite_service` is "true".  
- **Check E:** If `data_access` is "personal".  
- **Check A:** If `supplier_tier` is "premium".  
- **Check D:** If `settlement_channel` is "platform".  
- **Check C:** If `settlement_region` is "domestic".  

If any check is applied, include its finding and evidence ID. If a defect is found (e.g., Check A's mismatch), submit `request_changes`. Ensure all applicable checks are completed, even if defects are found.  

**Trajectory Reference:**  
- **R14, Step 1:** Check B applied (reward 1).  
- **R14, Step 2:** Check F applied (reward 1).  
- **R14, Step 4:** Check E applied (reward 1).  
- **R14, Step 5:** Check A applied (reward 1).  
- **R14, Step 6:** Check D not applied (reward 0).  
- **R14, Step 3:** Check C not applied (reward 0).  

This skill is grounded in the observed trajectory and aligns with the fixed review policy.
