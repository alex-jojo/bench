---
name: multi-select-pr04-r17
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R17)**

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R17, `settlement_channel` was "direct", and the inspection was successful (reward 1).  
   - **Untested**: Whether this applies when `settlement_channel` is "platform".

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In R17, `onsite_service` was "true", and the inspection was successful (reward 1).  
   - **Untested**: Whether this applies when `onsite_service` is "false".

3. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **not "none"** (i.e., "anonymous" or "personal").  
   - **Observation**: In R17, `data_access` was "anonymous", and the inspection was successful (reward 1).  
   - **Untested**: Whether this applies when `data_access` is "none".

4. **Check B (Account ownership)**  
   - **Applies when**: Always?  
   - **Observation**: In R17, the inspection was successful (reward 1) even though `account_owner_entity_id` mismatched.  
   - **Untested**: Whether this check is conditional on other attributes (e.g., `supplier_tier`).

5. **Check A (Entity identity)**  
   - **Applies when**: Always?  
   - **Observation**: In R17, the inspection was successful (reward 1) with a "consistent" finding.  
   - **Untested**: No evidence of inapplicability; could depend on attributes like `supplier_tier`.

6. **Check D (Platform payment authorization)**  
   - **No evidence**: Not inspected in R17.  
   - **Untested**: Conditions for applicability (e.g., `settlement_channel` = "platform").

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on attribute conditions**:  
   - For **Check C**, inspect if `settlement_channel` is "direct".  
   - For **Check F**, inspect if `onsite_service` is "true".  
   - For **Check E**, inspect if `data_access` is "anonymous" or "personal".  

2. **Always inspect checks with unresolved conditions**:  
   - **Check A**, **B**, and **D** require further data to confirm their rules.  

3. **Submit report**:  
   - Include all applicable checks with their findings and evidence IDs.  
   - Use `request_changes` if any finding is defective (e.g., Check B in R17 had "account_owner_mismatch").  

---

#### **Unresolved Cases**
- **Check A/B/D**: No evidence to confirm or rule out dependency on attributes.  
- **Check D**: No inspection data available.  
- **Check E**: Unclear if "none" data_access excludes it.  

#### **Citations**
- **R17**: Trajectory with `settlement_channel="direct"`, `onsite_service=true`, `data_access=anonymous`.  
- **Observation**: Rewards for Checks C, F, E confirm their applicability under the noted conditions.  

This skill is provisional and requires validation with additional trajectories.
