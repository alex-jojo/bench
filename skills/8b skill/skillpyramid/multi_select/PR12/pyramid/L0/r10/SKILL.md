---
name: multi-select-pr12-r10
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Inferred from R10 (Trajectory ID: R10)**
1. **Check B (Account ownership)**  
   - **Applicability**: Required when `supplier_tier` is **premium**.  
   - **Observation**: Applied in R10 (reward 1) with `supplier_tier = premium`.  
   - **Untested Possibility**: Could depend on `settlement_region` or `settlement_channel`, but evidence here ties it to `supplier_tier`.  
   - **Evidence**: Step 1, reward 1 for `check_id B` with `supplier_tier = premium`.

2. **Check D (Platform payment authorization)**  
   - **Applicability**: Required when `settlement_channel` is **platform**.  
   - **Observation**: Applied in R10 (reward 1) with `settlement_channel = platform`.  
   - **Untested Possibility**: Could depend on `settlement_region`, but evidence here ties it to `settlement_channel`.  
   - **Evidence**: Step 2, reward 1 for `check_id D` with `settlement_channel = platform`.

3. **Check E (Data processing terms)**  
   - **Applicability**: Required when `data_access` is **personal**.  
   - **Observation**: Applied in R10 (reward 1) with `data_access = personal`.  
   - **Untested Possibility**: Could depend on `onsite_service`, but evidence here ties it to `data_access`.  
   - **Evidence**: Step 3, reward 1 for `check_id E` with `data_access = personal`.

4. **Check A (Entity identity)**  
   - **Applicability**: Always required.  
   - **Observation**: Applied in R10 (reward 1) despite a defective finding (`subject_identity_mismatch`).  
   - **Untested Possibility**: Could depend on `settlement_region` or `settlement_channel`, but evidence here shows it is always applied.  
   - **Evidence**: Step 4, reward 1 for `check_id A` regardless of outcome.

#### **Unresolved Cases**
- **Check C (Direct settlement documents)** and **Check F (Onsite staff credentials)**:  
  - **No observations** in R10. Applicability rules remain unresolved.  
  - **Possible dependencies**:  
    - Check C: Could depend on `settlement_channel = direct` (untested).  
    - Check F: Could depend on `onsite_service = true` (untested).  

#### **Procedure for New Applications**
1. **Select applicable checks** based on attributes:  
   - Apply **B** if `supplier_tier = premium`.  
   - Apply **D** if `settlement_channel = platform`.  
   - Apply **E** if `data_access = personal`.  
   - Always apply **A**.  
2. **Inspect checks** in any order, using `inspect(application_id, check_id)`.  
3. **Submit findings** with `submit_report` after completing all applicable checks.  
4. **Decision**:  
   - Use `request_changes` if any applicable check has a defective finding (e.g., `check_id A`).  
   - Use `approve` if all applicable checks pass.  

#### **Key Constraints**
- **No dependency** on material quality or other checks.  
- **Budget**: 12 tool calls (including submission).  
- **Unproven rules**: Check C and F require further data.  

#### **Citations**
- **Check B**: Step 1, reward 1 (R10).  
- **Check D**: Step 2, reward 1 (R10).  
- **Check E**: Step 3, reward 1 (R10).  
- **Check A**: Step 4, reward 1 (R10).  

This skill is provisional and must be validated against additional trajectories.
