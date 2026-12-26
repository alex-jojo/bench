---
name: multi-select-pr11-r13
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

**Applicability Rules from Trajectory R13:**

1. **Check F (Onsite Staff Credentials):**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** In R13, `onsite_service: true` triggered Check F, which verified staff credentials.  
   - **Evidence:** Step 2 (reward 1) confirmed applicability.  

2. **Check C (Direct Settlement Documents):**  
   - **Possibly applies when:** `settlement_channel` is **direct**.  
   - **Observation:** In R13, `settlement_channel: direct` suggests Check C might apply, but it was **uninspected** in this episode.  
   - **Unresolved:** No direct evidence confirms applicability.  

3. **Check B (Account Ownership):**  
   - **Unresolved:** No attribute explicitly links Check B to the observed `account_owner_entity_id` match.  
   - **Observation:** Check B was applied (reward 1), but its dependency on attributes remains unclear.  

4. **Check A (Entity Identity):**  
   - **Unresolved:** No attribute explicitly links Check A to the observed `applicant_name` match.  
   - **Observation:** Check A was applied (reward 1), but its dependency on attributes remains unclear.  

5. **Checks D (Platform Payment Authorization) and E (Data Processing Terms):**  
   - **Unresolved:** No evidence in R13 indicates applicability.  
   - **Observation:** Not inspected in this episode.  

---

**Procedure for Future Applications:**

1. **Inspect Check F** if `onsite_service: true`.  
2. **Inspect Check C** if `settlement_channel: direct`.  
3. **Inspect Checks A and B** unconditionally (based on R13, though their attribute dependencies are unresolved).  
4. **Skip Checks D and E** unless `settlement_channel: platform` or `data_access: personal`, respectively.  

**Note:** This skill is provisional. Additional trajectories are needed to confirm rules for Checks A, B, D, and E. For example, a trajectory with `data_access: personal` would clarify Check E's applicability.  

**Cited Evidence:**  
- R13, Step 2 (Check F reward 1).  
- R13, Step 1 (Check A reward 1).  
- R13, Step 3 (Check B reward 1).
