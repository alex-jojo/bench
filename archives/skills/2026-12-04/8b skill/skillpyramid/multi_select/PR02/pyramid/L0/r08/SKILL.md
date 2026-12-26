---
name: multi-select-pr02-r08
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R08**
1. **Check C (Direct settlement documents)**  
   - **Applies if** `settlement_channel == "direct"`  
   - **Evidence**: Trajectory R08, Step 1 (reward 1).  
   - **Observation**: Applied for `settlement_channel: direct`.  

2. **Check B (Account ownership)**  
   - **Applies if** `onsite_service == true`  
   - **Evidence**: Trajectory R08, Step 2 (reward 1).  
   - **Observation**: Applied for `onsite_service: true`.  

3. **Check A (Entity identity)**  
   - **Applies if** `settlement_region == "overseas"`  
   - **Evidence**: Trajectory R08, Step 3 (reward 1).  
   - **Observation**: Applied for `settlement_region: overseas`.  

4. **Check D (Platform payment authorization)**  
   - **Does not apply if** `settlement_channel == "direct"`  
   - **Evidence**: Trajectory R08, Step 4 (reward 0).  
   - **Observation**: Inapplicable for `settlement_channel: direct`.  

5. **Check E (Data processing terms)**  
   - **Unresolved**: No observations in trajectory R08.  
   - **Possibility**: May depend on `data_access` or `supplier_tier`, but no evidence.  

6. **Check F (Onsite staff credentials)**  
   - **Unresolved**: No observations in trajectory R08.  
   - **Possibility**: May depend on `onsite_service` or `supplier_tier`, but no evidence.  

---

#### **Key Distinguishing Observations**
- **Tested Rules**:  
  - Check C and B are required when `settlement_channel == "direct"` and `onsite_service == true`, respectively.  
  - Check D is explicitly **not** required for `settlement_channel == "direct"`.  

- **Untested Possibilities**:  
  - Check E and F may depend on `data_access`, `supplier_tier`, or `onsite_service`, but no data in R08 resolves this.  
  - A single example (R08) cannot establish an "always" or "never" rule for checks E/F.  

---

#### **Procedure for Applying Rules**
1. **Select Applicable Checks**:  
   - Inspect checks based on the current application's attributes:  
     - `settlement_channel == "direct"` → Check C, D (if not ruled out).  
     - `onsite_service == true` → Check B.  
     - `settlement_region == "overseas"` → Check A.  

2. **Handle Defects**:  
   - If any check fails (e.g., Check A's "subject_identity_mismatch" in R08), include it in the report with `decision: "request_changes"`.  

3. **Submit Report**:  
   - Include only applicable checks with their findings and evidence IDs.  
   - Use `submit_report` on the 12th call (or earlier if all checks are completed).  

---

#### **Unresolved Cases**
- **Checks E and F**: No historical data to infer rules.  
- **Check D**: May apply when `settlement_channel == "platform"` (inferred from R08's reward 0 for direct).  

---

#### **Citations**
- **Check C**: Trajectory R08, Step 1.  
- **Check B**: Trajectory R08, Step 2.  
- **Check A**: Trajectory R08, Step 3.  
- **Check D**: Trajectory R08, Step 4.  

This skill is provisional and must be validated against additional trajectories for checks E and F.
