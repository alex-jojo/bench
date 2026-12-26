---
name: multi-select-pr02-r02
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R02)**

1. **Check A (Entity identity)**  
   - **Applicable when**: `data_access` is **not** `personal` (i.e., `anonymous` or `none`).  
   - **Observation**: In R02, `data_access` was `anonymous`, and the check was applicable (reward `1`).  
   - **Unresolved**: No evidence for `data_access = personal` or `none` to confirm exclusion.

2. **Check B (Account ownership)**  
   - **Applicable when**: `settlement_channel` is `platform`.  
   - **Observation**: In R02, `settlement_channel` was `platform`, and the check was applicable (reward `1`).  
   - **Unresolved**: No evidence for `settlement_channel = direct` to confirm inapplicability.

3. **Check F (Onsite staff credentials)**  
   - **Applicable when**: `onsite_service` is `true`.  
   - **Observation**: In R02, `onsite_service` was `false`, and the check was inapplicable (reward `0`).  
   - **Unresolved**: No evidence for `onsite_service = true` to confirm applicability.

4. **Checks C, D, E**  
   - **Unresolved**: No observations in R02; rules cannot be inferred.

---

#### **Procedure for Applying Rules**

1. **Inspect checks based on attribute conditions**:  
   - For **Check A**, inspect only if `data_access` is not `personal`.  
   - For **Check B**, inspect only if `settlement_channel` is `platform`.  
   - For **Check F**, inspect only if `onsite_service` is `true`.  

2. **Submit report**:  
   - Include only checks with confirmed applicability (via above rules).  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding**, submit `request_changes`. Otherwise, submit `approve`.

---

#### **Key Notes**
- **Unresolved cases**: Rules for checks C, D, E and edge cases (e.g., `data_access = personal`, `settlement_channel = direct`) are not covered by R02.  
- **No assumptions**: A single example cannot establish universal rules.  
- **Cite evidence**: R02 step 1 (Check A), step 3 (Check B), and step 2 (Check F) inform these provisional rules.  

--- 

**Example Application**:  
For an application with `settlement_channel = platform` and `onsite_service = false`, inspect **Check B** (applicable) and skip **Check F** (inapplicable).
