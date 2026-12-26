---
name: multi-select-pr04-r13
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
Based on the observed trajectory **R13**, the following checks apply under specific conditions:

1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In trajectory R13, `settlement_channel` was "platform", and the check was applicable (reward = 1).  
   - **Unruled-out possibility**: Not tested for `settlement_channel == "direct"`.  
   - **Evidence**: Direct settlement checks (e.g., Check C) may apply to "direct" channels, but this remains untested.

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In trajectory R13, `data_access` was "personal", and the check was applicable (reward = 1).  
   - **Unruled-out possibility**: Not tested for `data_access == "anonymous"` or "none".  
   - **Evidence**: Terms are required for personal data access, but no data exists for other access levels.

3. **Check A (Entity identity)**  
   - **Applies when**: `data_access == "personal"` **or** `onsite_service == true`  
   - **Observation**: In trajectory R13, both `data_access == "personal"` and `onsite_service == true` were true, and the check was applicable (reward = 1).  
   - **Unruled-out possibility**: Not tested for cases where only one of the two conditions holds.  
   - **Alternative explanation**: Could be required for all applications, but the policy restricts checks to depend on at most two attributes.

4. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In trajectory R13, `onsite_service == true`, but this check was **not inspected**.  
   - **Unruled-out possibility**: May have been omitted due to incomplete review.  
   - **Evidence**: The policy requires completing all applicable checks, so this omission may have contributed to the `task_success == false` outcome.

5. **Check B (Account ownership)**  
   - **No evidence of applicability**: No inspection was performed in trajectory R13.  
   - **Unruled-out possibility**: May depend on attributes not observed (e.g., `supplier_tier` or `settlement_region`).  

6. **Check C (Direct settlement documents)**  
   - **No evidence of applicability**: Not inspected in trajectory R13.  
   - **Unruled-out possibility**: Likely applies when `settlement_channel == "direct"`, but this remains untested.

---

#### **Procedure for Applying Rules**
1. **Identify attributes**: Use the application’s `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  
2. **Trigger checks**:  
   - **Check D**: If `settlement_channel == "platform"`.  
   - **Check E**: If `data_access == "personal"`.  
   - **Check A**: If `data_access == "personal"` **or** `onsite_service == true`.  
   - **Check F**: If `onsite_service == true`.  
   - **Check C**: If `settlement_channel == "direct"` (untested).  
   - **Check B**: No clear attribute dependency; untested.  
3. **Inspect and report**: For each applicable check, use `inspect()` and include findings in `submit_report()`.  
   - **Decision**: `approve` if all applicable checks are consistent; `request_changes` if any defective findings are observed.  

---

#### **Unresolved Cases**
- **Check A**: Cannot confirm if it applies solely to `data_access == "personal"` or also to `onsite_service == true` independently.  
- **Check B/F/C**: No observations confirm their conditions.  
- **Check F omission**: Trajectory R13’s incomplete review may have led to a failed outcome (`task_success == false`), but this is not directly attributable to the skill.  

**Cite**: Trajectory R13 (steps 1–4), reward = 1 for checks D, A, E; reward = 0 for submit_report.
