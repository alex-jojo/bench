---
name: multi-select-pr12-r07
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules  

#### **Applicability Rules**  
1. **Check E (Data processing terms)**  
   - **Applies if** `data_access` is `personal` (observed in trajectory R07, step 1).  
   - **Unresolved**: Could depend on other attributes (e.g., `supplier_tier`).  
   - **Evidence**: Trajectory R07, step 1 (reward 1 for check E).  

2. **Check A (Entity identity)**  
   - **Applies if** `supplier_tier` is `premium` (observed in trajectory R07, step 2).  
   - **Unresolved**: Could depend on `settlement_region` or other attributes.  
   - **Evidence**: Trajectory R07, step 2 (reward 1 for check A).  

3. **Check B (Account ownership)**  
   - **Applies if** `settlement_channel` is `direct` (observed in trajectory R07, step 3).  
   - **Unresolved**: Could depend on `onsite_service` or other attributes.  
   - **Evidence**: Trajectory R07, step 3 (reward 1 for check B).  

#### **Untested Possibilities**  
- **Check C (Direct settlement documents)**: No observations in R07. Applicability may depend on `settlement_region` or `settlement_channel`.  
- **Check D (Platform payment authorization)**: No observations in R07. Applicability may depend on `settlement_channel` or `settlement_region`.  
- **Check F (Onsite staff credentials)**: No observations in R07. Applicability may depend on `onsite_service` or `supplier_tier`.  

#### **Excluded Cases**  
- **Check E**: Not required if `data_access` is `none` or `anonymous` (inferred from policy).  
- **Check A**: Not required if `supplier_tier` is `standard` (inferred from policy).  
- **Check B**: Not required if `settlement_channel` is `platform` (inferred from policy).  

#### **Procedure for Future Applications**  
1. **Inspect applicable checks** based on the above rules (e.g., check E if `data_access` is `personal`).  
2. **Submit findings** with evidence IDs from successful inspections.  
3. **Decide** to `approve` if all applicable checks are consistent; otherwise, `request_changes`.  
4. **Preserve alternatives**: If a check’s rule is unresolved, inspect it in future cases to refine the policy.  

#### **Citations**  
- **Trajectory R07**: Steps 1–3 establish rules for checks E, A, and B.  
- **Policy**: Checks depend on at most two attributes, independent of IDs or material quality.  

**Note**: This skill is provisional and requires further validation with additional trajectories to confirm rules for checks C, D, and F.
