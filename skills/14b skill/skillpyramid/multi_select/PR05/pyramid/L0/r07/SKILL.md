---
name: multi-select-pr05-r07
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules**
From the observed trajectory (R07), the following conditions are inferred for each check:

1. **Check A (Entity identity)**  
   - **Observation**: Applied and rewarded (1) in this case.  
   - **Unresolved**: No explicit dependency on attributes (e.g., `supplier_tier`, `onsite_service`). May be **always required** or conditionally required (e.g., `supplier_tier == premium`).  
   - **Evidence**: Applied for application `P1` with `supplier_tier == premium` (Trajectory R07, Step 2).

2. **Check B (Account ownership)**  
   - **Observation**: Applied and rewarded (1) in this case.  
   - **Unresolved**: No attribute dependency identified. May be **always required** or tied to `onsite_service == true`.  
   - **Evidence**: Applied for application `P1` with `onsite_service == true` (Trajectory R07, Step 4).

3. **Check C (Direct settlement documents)**  
   - **Condition**: Required if `settlement_channel == direct`.  
   - **Observation**: Applied and rewarded (1) for `settlement_channel == direct` (Trajectory R07, Step 3).  
   - **Evidence**: Valid document confirmed for `settlement_channel == direct`.

4. **Check D (Platform payment authorization)**  
   - **Condition**: Required if `settlement_channel == platform`.  
   - **Observation**: Not applied in this case (`settlement_channel == direct`).  
   - **Unresolved**: No evidence of applicability here. May be **never required** for `settlement_channel == direct`.

5. **Check E (Data processing terms)**  
   - **Condition**: Likely required if `data_access == personal`.  
   - **Observation**: Not applied in this case (`data_access == anonymous`).  
   - **Unresolved**: No evidence of applicability here. Cannot confirm dependency.

6. **Check F (Onsite staff credentials)**  
   - **Condition**: Required if `onsite_service == true`.  
   - **Observation**: Applied and rewarded (1) for `onsite_service == true` (Trajectory R07, Step 1).  
   - **Evidence**: Validity check triggered due to `onsite_service == true`.

---

#### **Procedure for Applying Rules**
1. **Identify attributes** from the application (e.g., `settlement_channel`, `onsite_service`, `data_access`).  
2. **Select checks** based on inferred conditions:  
   - Always apply **Check C** if `settlement_channel == direct`.  
   - Always apply **Check F** if `onsite_service == true`.  
   - For **Checks A and B**, apply unconditionally (tentative; unresolved).  
   - Skip **Check D** if `settlement_channel != platform`.  
   - Skip **Check E** if `data_access != personal`.  
3. **Inspect** selected checks using `inspect(application_id, check_id)`.  
4. **Submit report** with findings and evidence IDs. Use `request_changes` if any finding is defective (e.g., `onsite_qualification_invalid`).  

---

#### **Unresolved Cases**
- **Checks A and B**: No attribute dependency confirmed; may be always required or tied to other factors.  
- **Check E**: No evidence for `data_access == personal`; cannot confirm applicability.  
- **Check D**: No evidence for `settlement_channel == platform`; cannot confirm applicability.  

**Note**: This skill is provisional and requires further data to confirm rules for Checks A, B, D, and E.
