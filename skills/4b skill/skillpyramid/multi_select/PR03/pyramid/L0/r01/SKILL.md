---
name: multi-select-pr03-r01
description: |
  Skill: Determining Applicability of Supplier Checks Based on Public Attributes
---

### Skill: Determining Applicability of Supplier Checks Based on Public Attributes

**Supported Rules:**

1. **Check A (Entity Identity):**  
   - **Applicability:** Always required.  
   - **Reason:** The check compares the applicant's name with the credential. In the trajectory, it was successfully applied (reward 1) regardless of public attributes. No attribute dependency observed.  

2. **Check B (Account Ownership):**  
   - **Applicability:** Always required.  
   - **Reason:** The check compares entity IDs. In the trajectory, it was applied (reward 1) regardless of public attributes. No attribute dependency observed.  

3. **Check D (Platform Payment Authorization):**  
   - **Applicability:** Required when `settlement_channel` is **platform**.  
   - **Evidence:** In the trajectory, `settlement_channel` was **direct**, leading to a reward of 0 (check not applicable). If `settlement_channel` is **platform**, this check applies.  

4. **Check E (Data Processing Terms):**  
   - **Applicability:** Required when `data_access` is **personal** or **anonymous**.  
   - **Evidence:** In the trajectory, `data_access` was **none**, leading to no inspection (untested). If `data_access` is **personal** or **anonymous**, this check applies.  

5. **Check F (Onsite Staff Credentials):**  
   - **Applicability:** Required when `onsite_service` is **true**.  
   - **Evidence:** In the trajectory, `onsite_service` was **false**, leading to no inspection (untested). If `onsite_service` is **true**, this check applies.  

---

**Unresolved Cases:**  
- **Check C (Direct Settlement Documents):**  
  - **Status:** Untested in the trajectory.  
  - **Possibility:** May depend on `settlement_region` (domestic) and `settlement_channel` (direct). Requires further evidence.  

- **Check E (Data Processing Terms):**  
  - **Status:** Untested in the trajectory.  
  - **Possibility:** May depend on `data_access` and `supplier_tier`, but no evidence in the trajectory.  

- **Check F (Onsite Staff Credentials):**  
  - **Status:** Untested in the trajectory.  
  - **Possibility:** May depend on `onsite_service` and `data_access`, but no evidence in the trajectory.  

---

**Procedure for Applying Rules:**  
1. **Check A:** Always apply.  
2. **Check B:** Always apply.  
3. **Check D:** Apply if `settlement_channel` is **platform**.  
4. **Check E:** Apply if `data_access` is **personal** or **anonymous**.  
5. **Check F:** Apply if `onsite_service` is **true**.  

**Submit Report:**  
- Include all applicable checks with findings and evidence IDs from the trajectory.  
- If any finding is defective (e.g., inconsistent), use `request_changes`; otherwise, use `approve`.  
- Complete all applicable checks even if defects are found.  

**Example from Trajectory R01:**  
- **Checks A and B:** Applied (reward 1).  
- **Check D:** Not applied (reward 0 due to `settlement_channel` being **direct**).  
- **Decision:** `approve` (no defects found in A and B).  

**Citations:**  
- Trajectory R01, step 1: Check A applied (reward 1).  
- Trajectory R01, step 2: Check B applied (reward 1).  
- Trajectory R01, step 3: Check D not applied (reward 0).  

**Unverified Assumptions:**  
- The policy may vary for checks not tested in this trajectory (C, E, F).  
- A single example (R01) does not confirm universal rules for untested checks.  

**Final Note:**  
Use the above rules to determine applicability. For untested checks, preserve alternative explanations and await further evidence.
