---
name: multi-select-pr04-r04
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules Inferred from Trajectory R04**
1. **Check B (Account ownership)**  
   - **Observation**: Applied in this case (reward=1).  
   - **Conditions**: The check applies when `onsite_service` is **true** (as in this instance).  
   - **Evidence**: Trajectory R04, step 1 (reward=1).  
   - **Unresolved**: Whether this rule applies to other combinations of `onsite_service` and other attributes (e.g., `supplier_tier` or `settlement_region`).  

2. **Check C (Direct settlement documents)**  
   - **Observation**: Did not apply (reward=0).  
   - **Conditions**: The check may **not apply** when `settlement_channel` is **direct** and `settlement_region` is **domestic** (as in this instance).  
   - **Evidence**: Trajectory R04, step 2 (reward=0).  
   - **Unresolved**: Whether this rule depends on `data_access` or other attributes. No further data is available to confirm or refute this.  

3. **Check E (Data processing terms)**  
   - **Observation**: Applied in this case (reward=1).  
   - **Conditions**: The check applies when `data_access` is **not "none"** (as in this instance: `data_access="anonymous"`).  
   - **Evidence**: Trajectory R04, step 3 (reward=1).  
   - **Unresolved**: Whether this rule also applies when `data_access="personal"` or if other attributes (e.g., `supplier_tier`) influence it.  

---

#### **Procedure for Applying Rules and Submitting Reports**
1. **Inspect Checks Based on Attributes**:  
   - **Check B**: Always inspect if `onsite_service=true`.  
   - **Check C**: Inspect only if `settlement_channel` is **not** "direct" or `settlement_region` is **not** "domestic" (unconfirmed).  
   - **Check E**: Always inspect if `data_access` is "anonymous" or "personal".  

2. **Report Submission**:  
   - Include **only** checks with a confirmed applicability (reward=1 or material defect).  
   - If any applicable check has a **defective finding** (e.g., `account_owner_mismatch` in this case), submit `decision="request_changes"`.  
   - Example: In this trajectory, checks B and E were included in the report due to their confirmed applicability.  

3. **Unresolved Cases**:  
   - **Check C**: Requires further data to confirm applicability rules.  
   - **Check D, F**: No observations in this trajectory; applicability remains unknown.  

---

#### **Key Notes**
- **Single Example Limitation**: The rules above are provisional and based on one trajectory. They may not generalize to all cases.  
- **Material Validity vs. Applicability**: A defective finding (e.g., `account_owner_mismatch`) does not negate the check's applicability.  
- **Budget Constraints**: Always prioritize inspecting checks with confirmed applicability rules to avoid exhausting the 12-call budget.  

**Cite**: Trajectory R04 (steps 1–4), reward annotations, and public attribute values.
