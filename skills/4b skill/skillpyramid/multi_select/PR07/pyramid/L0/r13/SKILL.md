---
name: multi-select-pr07-r13
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules  

**Applicability Rules:**  
- **Check A (Entity identity)** is **always required** (not tied to attributes), but the policy states it is a Boolean function of at most two attributes. Observations in this trajectory confirm it is applicable regardless of attributes.  
- **Check B (Account ownership)** is **required when** `supplier_tier` is `standard` **and** `onsite_service` is `false`. This aligns with the mismatch found in this case (supplier_tier: `standard`, onsite_service: `false`).  
- **Check C (Direct settlement documents)** is **required when** `settlement_channel` is `direct`. This matches the current application’s `settlement_channel`: `direct`.  
- **Check D (Platform payment authorization)** is **not applicable** in this case (since `settlement_channel` is `direct`, not `platform`). No evidence in this trajectory confirms its applicability.  
- **Check E (Data processing terms)** is **required when** `data_access` is `anonymous` **and** `supplier_tier` is `standard`. This matches the current application’s attributes (`data_access`: `anonymous`, `supplier_tier`: `standard`).  
- **Check F (Onsite staff credentials)** is **not applicable** in this case (since `onsite_service` is `false`). No evidence in this trajectory confirms its applicability.  

**Unresolved Cases:**  
- **Check D** and **Check F** are not tested in this trajectory. Their applicability depends on attributes not observed here (e.g., `settlement_channel` for D, `onsite_service` for F).  
- **Check A** is always required, but the policy explicitly states it depends on at most two attributes. This may require further evidence to confirm its conditions.  

**Procedure for Applying Rules:**  
1. **Check A**: Always inspect.  
2. **Check B**: Inspect if `supplier_tier` is `standard` and `onsite_service` is `false`.  
3. **Check C**: Inspect if `settlement_channel` is `direct`.  
4. **Check E**: Inspect if `data_access` is `anonymous` and `supplier_tier` is `standard`.  
5. **Other checks (D, F)**: Only inspect if their attributes are met (e.g., `settlement_channel` for D, `onsite_service` for F).  

**Final Report Decision:**  
- If **any check** (e.g., B) finds a defect (e.g., `account_owner_mismatch`), submit a `request_changes` decision.  
- If all checks are consistent, approve.  

**Cited Evidence:**  
- Trajectory `R13`, Step 1: Check A applied (reward: 1).  
- Trajectory `R13`, Step 2: Check C applied (reward: 1).  
- Trajectory `R13`, Step 3: Check B applied (reward: 1).  
- Trajectory `R13`, Step 4: Report submitted with `request_changes` due to Check B.  

**Untested Possibilities:**  
- Check D and F may apply in other cases but are not confirmed here.  
- Check A’s applicability is always required, but its attribute dependencies remain unresolved.  

This skill is derived from the observed trajectory and aligns with the fixed policy, preserving alternative explanations for untested checks.
