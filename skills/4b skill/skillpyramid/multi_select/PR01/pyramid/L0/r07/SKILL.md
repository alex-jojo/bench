---
name: multi-select-pr01-r07
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules  

#### **Applicability Rules**  
1. **Check A (Entity Identity)**  
   - **Applies always** (rewarded 1 in the trajectory).  
   - **Conditions**: Independent of public attributes.  
   - **Finding**: Consistent (applicant name matches credential).  

2. **Check B (Account Ownership)**  
   - **Applies always** (rewarded 1 in the trajectory).  
   - **Conditions**: Independent of public attributes.  
   - **Finding**: Consistent (account owner’s entity ID matches applicant’s).  

3. **Check F (Onsite Staff Credentials)**  
   - **Does not apply when** `onsite_service` is `false` (rewarded 0 in the trajectory).  
   - **Conditions**: Dependent on `onsite_service`.  
   - **Finding**: Consistent (staff credentials validated), but **not required** when onsite service is off-site.  

#### **Tested Possibilities vs. Ruled-Out Cases**  
- **Untested possibility**: Check F might apply when `onsite_service` is `true`.  
- **Ruled-out by evidence**: Check F is **not required** when `onsite_service` is `false` (e.g., in the trajectory, `onsite_service` was `false`, and Check F was not required).  

#### **Unresolved Cases**  
- **Checks C, D, E**: Not inspected in the trajectory. Their applicability depends on attributes like `settlement_region`, `settlement_channel`, `data_access`, or `supplier_tier`, but no evidence is provided to confirm or deny their rules.  

#### **Procedure for Applying Rules**  
1. **Check A**: Always apply.  
2. **Check B**: Always apply.  
3. **Check F**: Apply **only if** `onsite_service` is `true`.  
4. **Other checks (C, D, E)**: Inspect based on public attributes (e.g., `settlement_region` for Check C, `data_access` for Check E).  

#### **Report Submission**  
- **Include** all checks with findings and evidence IDs from successful inspections.  
- **Decision**: `approve` if all checks are consistent; `request_changes` if any finding is defective.  

#### **Citations**  
- **Trajectory R07, Step 1**: Check A applied (reward 1).  
- **Trajectory R07, Step 2**: Check F applied (reward 0, `onsite_service` = false).  
- **Trajectory R07, Step 3**: Check B applied (reward 1).  

This skill is derived from the observed conditions and rewards in the trajectory, preserving alternative explanations for untested checks.
