---
name: multi-select-pr12-r15
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Trajectory R15**
1. **Check F (Onsite staff credentials)**  
   - **Applicability**: Required **if** `onsite_service` is `true`.  
   - **Evidence**: Inspected in R15 (step 1), reward 1. The finding was `onsite_qualification_invalid` due to `qualification_valid: false`.  
   - **Untested Possibility**: Could depend on additional attributes (e.g., `supplier_tier`), but this example confirms `onsite_service` as the sole determinant.  

2. **Check E (Data processing terms)**  
   - **Applicability**: Required **if** `data_access` is `anonymous`.  
   - **Evidence**: Inspected in R15 (step 2), reward 1. The finding was `consistent` with terms `purpose_limitation`, `access_control`, and `deletion` present.  
   - **Untested Possibility**: Could also depend on `supplier_tier` (e.g., `premium`), but this example links it to `data_access`.  

3. **Check A (Entity identity)**  
   - **Applicability**: Always required (no attribute dependency identified).  
   - **Evidence**: Inspected in R15 (step 3), reward 1. The finding was `consistent` with `applicant_name` and `credential_name` matching.  
   - **Untested Possibility**: Could depend on `settlement_region` or `supplier_tier`, but this example shows no such link.  

4. **Check B (Account ownership)**  
   - **Applicability**: Always required (no attribute dependency identified).  
   - **Evidence**: Inspected in R15 (step 4), reward 1. The finding was `consistent` with `applicant_entity_id` matching the account owner.  
   - **Untested Possibility**: Could depend on `settlement_channel` or `data_access`, but this example shows no such link.  

5. **Checks C, D**: **Not Determined**  
   - **Untested Possibility**: May depend on attributes like `settlement_region` (e.g., `overseas` for C) or `settlement_channel` (e.g., `platform` for D).  
   - **Evidence**: Not inspected in R15.  

#### **Decision Logic**  
- **Submit `request_changes`** if any applicable check has a defective finding (e.g., `onsite_qualification_invalid` in Check F).  
- **Approve** if all applicable checks pass.  

#### **Unresolved Cases**  
- **Check C (Direct settlement documents)**: Requires further data to determine if it depends on `settlement_region` or `settlement_channel`.  
- **Check D (Platform payment authorization)**: Requires further data to determine if it depends on `settlement_channel` or `settlement_region`.  

#### **Procedure for New Applications**  
1. Inspect **Check F** if `onsite_service` is `true`.  
2. Inspect **Check E** if `data_access` is `anonymous`.  
3. Inspect **Checks A and B** unconditionally.  
4. Inspect **Checks C and D** based on unresolved rules (e.g., `settlement_region` for C, `settlement_channel` for D).  
5. Submit `request_changes` if any defective findings exist; otherwise, approve.  

#### **Citations**  
- **Check F**: Trajectory R15, step 1 (reward 1, `onsite_service: true`).  
- **Check E**: Trajectory R15, step 2 (reward 1, `data_access: anonymous`).  
- **Checks A and B**: Trajectory R15, steps 3–4 (reward 1).  

This skill preserves alternative explanations (e.g., potential dependencies on untested attributes) and avoids overgeneralization.
