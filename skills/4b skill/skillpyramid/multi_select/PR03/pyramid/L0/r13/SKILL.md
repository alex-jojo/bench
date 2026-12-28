---
name: multi-select-pr03-r13
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

#### **Applicability Rules for Checks A, B, and E**  
1. **Check A (Entity Identity)**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Evidence**: In the trajectory (R13, step 3), Check A was inspected and found consistent (reward = 1) when the supplier tier was **premium**.  
   - **Unresolved**: No evidence rules out applicability for other tiers (e.g., standard).  

2. **Check B (Account Ownership)**  
   - **Applies when**: `supplier_tier` is **premium**.  
   - **Evidence**: In the trajectory (R13, step 1), Check B was inspected and found to have an account owner mismatch (reward = 1) when the supplier tier was **premium**.  
   - **Unresolved**: No evidence rules out applicability for other tiers (e.g., standard).  

3. **Check E (Data Processing Terms)**  
   - **Applies when**: `data_access` is **personal** or **anonymous**.  
   - **Evidence**: In the trajectory (R13, step 2), Check E was inspected and found consistent (reward = 0) when `data_access` was **none**, indicating it does not apply in this case.  
   - **Unresolved**: No evidence rules out applicability for `data_access` = **personal** or **anonymous**.  

---

#### **Untested Possibilities**  
- **Checks C (Direct Settlement Documents), D (Platform Payment Authorization), and F (Onsite Staff Credentials)**:  
  - **Evidence**: None of these checks were inspected in the trajectory (R13).  
  - **Unresolved**: Their applicability depends on attributes like `settlement_region`, `settlement_channel`, `onsite_service`, or `data_access`, but no observations or rewards are available to confirm rules.  

---

#### **Key Inferences**  
- **Check A and B** are **always required** when the supplier tier is **premium**, as per the trajectory.  
- **Check E** is **not required** when `data_access` is **none**, but its applicability for other values (e.g., personal/anonymous) remains untested.  
- **Other checks (C, D, F)** are **not determined** by the current evidence, requiring further observations.  

---

#### **Procedure for Applying Rules**  
1. **For Check A**: Inspect if `supplier_tier` is **premium**.  
2. **For Check B**: Inspect if `supplier_tier` is **premium**.  
3. **For Check E**: Inspect if `data_access` is **personal** or **anonymous**.  
4. **For Other Checks (C, D, F)**: Inspect based on attributes (e.g., `settlement_region`, `onsite_service`, etc.) but no rules are confirmed.  

**Submit a report** with findings from all applicable checks, using evidence IDs from successful inspections. If any finding is defective (e.g., mismatched entity IDs), use `request_changes`.  

**Note**: This skill is provisional and may require refinement with additional trajectories.
