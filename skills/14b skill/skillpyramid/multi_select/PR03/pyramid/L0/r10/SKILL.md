---
name: multi-select-pr03-r10
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R10)**

1. **Check E (Data processing terms)**  
   - **Applies when:** `data_access` is **not** `none` (i.e., `anonymous` or `personal`).  
   - **Observation:** In R10, `data_access` was `anonymous`, and the check was required. The finding was defective (`data_terms_missing`), but the rule applies regardless of material validity.  
   - **Unresolved:** Whether `supplier_tier` (e.g., `premium`) influences this check. No evidence in this trajectory.

2. **Check F (Onsite staff credentials)**  
   - **Applies when:** `onsite_service` is `true`.  
   - **Observation:** In R10, `onsite_service` was `true`, and the check was required. The finding was consistent.  
   - **Unresolved:** Whether `supplier_tier` or `settlement_region` affects this check.

3. **Check A (Entity identity)**  
   - **Applies when:** `onsite_service` is `true` (correlated in R10).  
   - **Observation:** In R10, `onsite_service` was `true`, and the check was required. The finding was consistent.  
   - **Unresolved:** Whether this check is always required or depends on other attributes (e.g., `data_access`).

4. **Check B (Account ownership)**  
   - **Applies when:** `supplier_tier` is `premium`.  
   - **Observation:** In R10, `supplier_tier` was `premium`, and the check was required. The finding was consistent.  
   - **Unresolved:** Whether this check applies to `standard` tier suppliers.

5. **Check C (Direct settlement documents)**  
   - **Unresolved:** No inspection in R10. Likely depends on `settlement_channel` (e.g., `direct`), but this is unconfirmed.  
   - **Unresolved:** Whether `settlement_region` (e.g., `domestic`) influences this check.

6. **Check D (Platform payment authorization)**  
   - **Unresolved:** No inspection in R10. Likely depends on `settlement_channel` (e.g., `platform`), but this is unconfirmed.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes:**  
   - For `data_access` ≠ `none`: Inspect **E**.  
   - For `onsite_service` = `true`: Inspect **A** and **F**.  
   - For `supplier_tier` = `premium`: Inspect **B**.  
   - For `settlement_channel` = `direct`: Consider **C** (unconfirmed).  
   - For `settlement_channel` = `platform`: Consider **D** (unconfirmed).  

2. **Submit report:**  
   - Include findings for all applicable checks.  
   - Use `request_changes` if any finding is defective (e.g., **E** in R10).  
   - Do not include checks with unconfirmed applicability (e.g., **C**, **D**).  

---

#### **Unresolved Cases**
- **Check A:** Could be always required or tied to `onsite_service`.  
- **Check B:** May apply to `standard` tier suppliers.  
- **Checks C/D:** No evidence in R10; depend on `settlement_channel` but require further data.  

**Cite:** Trajectory R10 (steps 1–5) confirms rules for **E**, **F**, and partial rules for **A** and **B**. Other checks require additional observations.
