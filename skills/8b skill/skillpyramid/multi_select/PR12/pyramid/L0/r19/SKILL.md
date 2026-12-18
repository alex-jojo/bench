---
name: multi-select-pr12-r19
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Derived from Trajectory R19**
1. **Check C (Direct settlement documents)**  
   - **Applicable** when `settlement_channel == "direct"`.  
   - **Evidence**: Trajectory R19 (step 2) inspected check C with reward 1, confirming applicability for `settlement_channel: direct`.  
   - **Unresolved**: No data for `settlement_channel: platform` to confirm exclusivity.

2. **Check A (Entity identity)**  
   - **Applicable** when `supplier_tier == "premium"`.  
   - **Evidence**: Trajectory R19 (step 3) inspected check A with reward 1, confirming applicability for `supplier_tier: premium`.  
   - **Unresolved**: No data for `supplier_tier: standard` to confirm exclusivity.

3. **Check E (Data processing terms)**  
   - **Inapplicable** when `data_access == "none"`.  
   - **Evidence**: Trajectory R19 (step 1) inspected check E with reward 0, indicating inapplicability for `data_access: none`.  
   - **Unresolved**: No data for `data_access: personal` or `data_access: anonymous` to confirm conditions for applicability.

#### **Unresolved Cases**
- **Check B (Account ownership)**: No observations in R19. Applicability may depend on attributes like `supplier_tier` or `settlement_region`, but no evidence is available.  
- **Check D (Platform payment authorization)**: No observations in R19. Applicability may depend on `settlement_channel: platform` or `settlement_region`, but no evidence is available.  
- **Check F (Onsite staff credentials)**: No observations in R19. Applicability may depend on `onsite_service` or `supplier_tier`, but no evidence is available.  

#### **Procedure for New Applications**
1. **Inspect applicable checks** based on the above rules:  
   - Check C if `settlement_channel == "direct"`.  
   - Check A if `supplier_tier == "premium"`.  
   - Check E if `data_access != "none"`.  
2. **Submit findings** with evidence IDs from successful inspections.  
3. **Decision**:  
   - `approve` if all applicable checks are consistent.  
   - `request_changes` if any applicable check has a defective finding.  

#### **Citations**
- **Check C applicability**: Trajectory R19, step 2 (reward 1).  
- **Check A applicability**: Trajectory R19, step 3 (reward 1).  
- **Check E inapplicability**: Trajectory R19, step 1 (reward 0).  

This skill is limited to the conditions observed in R19. Additional trajectories may refine or contradict these rules.
