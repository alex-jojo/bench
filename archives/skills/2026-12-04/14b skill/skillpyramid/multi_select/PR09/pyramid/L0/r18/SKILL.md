---
name: multi-select-pr09-r18
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R18)**

1. **Check A (Entity identity)**  
   - **Observation**: Applied in this case (reward = 1).  
   - **Evidence**: The applicant's name matched the credential name.  
   - **Unresolved Condition**: No explicit attribute dependency identified. May be always required, or tied to `supplier_name` presence (always true). Further data needed to confirm.

2. **Check B (Account ownership)**  
   - **Observation**: Applied (reward = 1).  
   - **Evidence**: Applicant and account owner entity IDs matched.  
   - **Likely Dependency**: `settlement_channel = platform` **and** `supplier_tier = premium` (both true in this case).  
   - **Unresolved**: Not confirmed; requires testing other combinations.

3. **Check C (Direct settlement documents)**  
   - **Observation**: Not inspected in this episode.  
   - **Unresolved**: No evidence of conditions. Likely tied to `settlement_region` or `settlement_channel = direct`.

4. **Check D (Platform payment authorization)**  
   - **Observation**: Not inspected in this episode.  
   - **Unresolved**: No evidence. May depend on `settlement_channel = platform` and/or `supplier_tier`.

5. **Check E (Data processing terms)**  
   - **Observation**: Applied (reward = 1).  
   - **Evidence**: Terms were present for `data_access = personal`.  
   - **Likely Dependency**: `data_access = personal` **or** `data_access = anonymous`.

6. **Check F (Onsite staff credentials)**  
   - **Observation**: Applied (reward = 1).  
   - **Evidence**: `onsite_service = true` triggered the check.  
   - **Confirmed Dependency**: `onsite_service = true` → check required.

---

#### **Procedure for Applying Rules**
1. **Inspect Checks Based on Attributes**:  
   - **Check E**: If `data_access = personal` or `anonymous`, inspect.  
   - **Check F**: If `onsite_service = true`, inspect.  
   - **Check B**: If `settlement_channel = platform` and `supplier_tier = premium`, inspect.  
   - **Check A**: Always inspect (tentative; requires confirmation).  

2. **Report Findings**:  
   - Include only checks where applicability was confirmed (e.g., reward = 1).  
   - If any check finds a defect (e.g., `onsite_qualification_invalid` in this case), submit `request_changes`.  

3. **Unresolved Cases**:  
   - **Check A**: Needs more data to confirm dependency.  
   - **Check B**: Hypothesized rule requires testing other combinations.  
   - **Check C/D**: No evidence; may depend on `settlement_region` or `settlement_channel`.  

---

#### **Citations**
- **Trajectory R18**:  
  - Check A: `reward = 1` (step 1).  
  - Check B: `reward = 1` (step 3) with `supplier_tier = premium`, `settlement_channel = platform`.  
  - Check E: `reward = 1` (step 2) with `data_access = personal`.  
  - Check F: `reward = 1` (step 4) with `onsite_service = true`.  

--- 

**Note**: This skill is provisional. A single example cannot confirm always/never rules. Further testing is required for unresolved checks (A, B, C, D).
