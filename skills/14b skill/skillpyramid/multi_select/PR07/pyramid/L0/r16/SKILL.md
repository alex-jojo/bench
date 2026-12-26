---
name: multi-select-pr07-r16
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Observed Conditions and Applicability Rules**
Based on the trajectory **R16** (application `P1`), the following checks were applied and their conditions inferred:

1. **Check F (Onsite Staff Credentials)**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** `onsite_service: true` → Check F was inspected and returned `onsite_qualification_invalid` (evidence `V1`).  
   - **Unresolved:** No data on whether `onsite_service: false` excludes this check.  

2. **Check C (Direct Settlement Documents)**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** `settlement_channel: direct` → Check C was inspected and returned `consistent` (evidence `V3`).  
   - **Unresolved:** No data on whether `settlement_channel: platform` excludes this check.  

3. **Check E (Data Processing Terms)**  
   - **Applies when:** `data_access` is **personal**.  
   - **Observation:** `data_access: personal` → Check E was inspected and returned `consistent` (evidence `V4`).  
   - **Unresolved:** No data on whether `data_access: anonymous` or `none` excludes this check.  

4. **Check A (Entity Identity)**  
   - **Applies when:** **Unknown** (only one example).  
   - **Observation:** Check A was inspected and returned `consistent` (evidence `V2`).  
   - **Unresolved:** No conditions can be inferred due to limited data.  

5. **Check B (Account Ownership)**  
   - **Applies when:** **Unknown** (only one example).  
   - **Observation:** Check B was inspected and returned `consistent` (evidence `V5`).  
   - **Unresolved:** No conditions can be inferred due to limited data.  

6. **Check D (Platform Payment Authorization)**  
   - **Not tested** in this trajectory.  
   - **Unresolved:** No data to determine applicability conditions.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
2. **Apply checks** based on observed conditions:  
   - **Check F** if `onsite_service: true`.  
   - **Check C** if `settlement_channel: direct`.  
   - **Check E** if `data_access: personal`.  
   - **Check A, B, D** require additional data to confirm conditions.  
3. **Inspect each applicable check** using `inspect(application_id, check_id)`.  
4. **Submit a report** with findings and evidence IDs. If any check has a defective finding (e.g., `onsite_qualification_invalid`), use `decision: request_changes`.  

---

#### **Unresolved Cases**
- **Check A and B** require more examples to determine conditions (e.g., dependency on `supplier_tier: premium`).  
- **Check D** remains untested and unclassified.  
- **No evidence** rules out checks for combinations like `settlement_channel: platform` or `data_access: anonymous`.  

**Cite:** Trajectory `R16`, steps 1–5 (evidence IDs `V1–V5`).
