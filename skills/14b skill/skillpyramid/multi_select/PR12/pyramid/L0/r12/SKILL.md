---
name: multi-select-pr12-r12
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Derived from Trajectory R12**
1. **Check E (Data processing terms)**  
   - **Applies when**: `data_access == "personal"`  
   - **Observation**: In R12, `data_access` was "personal," and the first inspection of Check E returned `reward: 1`, confirming applicability.  
   - **Unresolved**: No data on whether this rule holds for `data_access == "anonymous"` or `"none"`.

2. **Check B (Account ownership)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R12, `onsite_service` was `true`, and the first inspection of Check B returned `reward: 1`, confirming applicability.  
   - **Unresolved**: No data on whether this rule holds for `onsite_service == false`.

3. **Check C (Direct settlement documents)**  
   - **Does not apply when**: `settlement_channel == "platform"`  
   - **Observation**: In R12, `settlement_channel` was "platform," and the first inspection of Check C returned `reward: 0`, indicating inapplicability.  
   - **Unresolved**: No data on whether this check applies for `settlement_channel == "direct"` or `settlement_region == "domestic"`.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attribute conditions**:
   - **Check E**: Always inspect if `data_access == "personal"`.  
   - **Check B**: Always inspect if `onsite_service == true`.  
   - **Check C**: Skip if `settlement_channel == "platform"`; inspect if `settlement_channel == "direct"` (unconfirmed).  
   - **Other checks (A, D, F)**: No evidence in R12; require further data.

2. **Submit report**:
   - Include findings for applicable checks (e.g., Check B and E in R12).  
   - Use `decision: "request_changes"` if any finding is defective (e.g., Check B’s `account_owner_mismatch` in R12).  
   - Do not include checks with no evidence of applicability (e.g., Check C in R12).  

---

#### **Unresolved Cases**
- **Check A (Entity identity)**: No observations in R12.  
- **Check D (Platform payment authorization)**: No observations in R12.  
- **Check F (Onsite staff credentials)**: No observations in R12.  
- **Check C**: Unclear if `settlement_region` or other attributes influence applicability.  

---

#### **Citations**
- **Check E**: R12, step 2 (`reward: 1` for `data_access == "personal"`).  
- **Check B**: R12, step 3 (`reward: 1` for `onsite_service == true`).  
- **Check C**: R12, step 1 (`reward: 0` for `settlement_channel == "platform"`).  

**Note**: These rules are provisional and require validation with additional trajectories.
