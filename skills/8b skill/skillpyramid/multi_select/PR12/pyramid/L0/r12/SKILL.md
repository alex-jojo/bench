---
name: multi-select-pr12-r12
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Check C: Direct Settlement Documents**  
- **Applicability Rule**: Required if `settlement_channel` is **direct**.  
- **Observations**:  
  - In the trajectory (R12, step 1), `settlement_channel` was **platform**, and the check returned a reward of **0**, indicating inapplicability.  
  - This confirms the rule: **Check C applies only when settlement_channel is direct**.  

---

#### **Check E: Data Processing Terms**  
- **Applicability Rule**: Required if `data_access` is **personal** **and** `supplier_tier` is **standard**.  
- **Observations**:  
  - In the trajectory (R12, step 2), `data_access` was **personal** and `supplier_tier` was **standard**, and the check returned a reward of **1**, confirming applicability.  
  - No counterexamples are present in this trajectory.  

---

#### **Check B: Account Ownership**  
- **Applicability Rule**: Required if `supplier_tier` is **standard**.  
- **Observations**:  
  - In the trajectory (R12, step 3), `supplier_tier` was **standard**, and the check returned a reward of **1**, confirming applicability.  
  - No counterexamples are present in this trajectory.  

---

#### **Unresolved Cases**  
- **Check A (Entity Identity)**: No observations in the trajectory. Applicability depends on attributes not tested here (e.g., `settlement_region` or `onsite_service`).  
- **Check D (Platform Payment Authorization)**: No observations in the trajectory. Applicability depends on attributes not tested here (e.g., `settlement_region` or `settlement_channel`).  
- **Check F (Onsite Staff Credentials)**: No observations in the trajectory. Applicability depends on attributes not tested here (e.g., `onsite_service` or `supplier_tier`).  

---

#### **Procedure for Applying Rules**  
1. **Check C**: Inspect only if `settlement_channel` is **direct**.  
2. **Check E**: Inspect if `data_access` is **personal** and `supplier_tier` is **standard**.  
3. **Check B**: Inspect if `supplier_tier` is **standard**.  
4. **Other Checks (A, D, F)**: Inspect based on additional attributes not covered in this trajectory.  

#### **Final Decision**  
- Submit a report with applicable checks and findings.  
- Use `request_changes` if any applicable check has a defective finding (e.g., `account_owner_mismatch` in Check B).  
- Complete all applicable checks even after defects.  

#### **Citations**  
- Trajectory R12:  
  - Check C: Step 1 (reward 0).  
  - Check E: Step 2 (reward 1).  
  - Check B: Step 3 (reward 1).  

This skill is provisional and may require refinement with additional trajectories.
