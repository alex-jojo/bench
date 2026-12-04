---
name: multi-select-pr04-r03
description: |
  Provisional Skill for Supplier Application Review with Reused Applicability Logic
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the trajectory **R03** and observations, the following rules are provisionally inferred for each check:

1. **Check A (Entity identity)**  
   - **Observation**: Applied and rewarded `1` in this case.  
   - **Rule**: Likely **always required** (no attribute dependency observed).  
   - **Unresolved**: No attributes directly link to this check in the provided data. Further evidence is needed to confirm if it depends on attributes like `onsite_service` (true in this case).  

2. **Check C (Direct settlement documents)**  
   - **Observation**: Rewarded `0` (inapplicable) when `settlement_channel` was `platform`.  
   - **Rule**: **Required only if `settlement_channel` is `direct`**.  
   - **Evidence**: Trajectory R03 (step 3).  

3. **Check E (Data processing terms)**  
   - **Observation**: Rewarded `1` (applicable) when `data_access` was `personal`.  
   - **Rule**: **Required if `data_access` is `personal`**.  
   - **Evidence**: Trajectory R03 (step 1).  

4. **Check D (Platform payment authorization)**  
   - **Observation**: Not inspected in this trajectory.  
   - **Unresolved**: No evidence to determine dependency. May be required if `settlement_channel` is `platform`, but this is speculative.  

5. **Check B (Account ownership)**  
   - **Observation**: Not inspected in this trajectory.  
   - **Unresolved**: No evidence to determine dependency. Could relate to `supplier_tier` (e.g., `premium`), but this is unconfirmed.  

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Not inspected in this trajectory.  
   - **Unresolved**: May be required if `onsite_service` is `true` (as in this case), but no evidence exists.  

---

#### **Procedure for Applying Rules**
1. **Delegate to shared applicability logic**:  
   [reuse skill: determine-check-applicability-based-on-attributes | when: determining which checks to inspect | provides: list of applicable check IDs]

2. **Inspect checks based on shared logic output**:  
   - Use the list of applicable check IDs from the shared skill to guide inspection steps.  
   - For each applicable check, perform the required inspection and record findings and evidence IDs.  

3. **Submit report**:  
   - Include only checks identified as applicable by the shared logic.  
   - Use findings and evidence IDs from inspections.  
   - Decide `approve` if all applicable checks are consistent; otherwise, `request_changes`.  

---

#### **Unresolved Cases**
- **Check A**: No attribute dependency confirmed.  
- **Check D, B, F**: No evidence in this trajectory to determine rules.  
- **Check C**: Confirmed rule (`settlement_channel` = `direct`), but no evidence for `platform` cases.  

**Cite**: Trajectory R03 (steps 1–4).
