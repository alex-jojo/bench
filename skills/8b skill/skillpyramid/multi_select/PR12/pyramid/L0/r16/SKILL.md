---
name: multi-select-pr12-r16
description: |
  Provisional Skill: Supplier Review Applicability Rules
---

### Provisional Skill: Supplier Review Applicability Rules

#### **Applicability Rules**
1. **Check A (Entity identity)**  
   - **Applies when**: `data_access == "none"`  
   - **Evidence**: In trajectory R16, check A was rewarded (reward=1) when `data_access` was "none". This suggests the rule is triggered by this attribute.  
   - **Unresolved**: No counterexamples or additional data to confirm exclusivity.  

2. **Check B (Account ownership)**  
   - **Applies when**: `supplier_tier == "standard"`  
   - **Evidence**: In trajectory R16, check B was rewarded (reward=1) when `supplier_tier` was "standard". This aligns with the rule.  
   - **Unresolved**: No evidence of other tiers (e.g., "premium") to test exclusivity.  

3. **Check F (Onsite staff credentials)**  
   - **Not applicable under current conditions**: First inspection (step 1) returned reward=0, suggesting it does not apply when `data_access == "none"` and `onsite_service == true`.  
   - **Unresolved**: Could apply under other combinations (e.g., `data_access == "personal"`).  

#### **Distinguished Possibilities**
- **Tested**:  
  - Check A and B are applicable under the observed conditions.  
  - Check F is **not** applicable when `data_access == "none"` (reward=0).  

- **Untested**:  
  - Check C (Direct settlement documents) and D (Platform payment authorization) require further data to determine their conditions.  
  - Check E (Data processing terms) and F (Onsite staff credentials) may depend on other attributes (e.g., `settlement_region`, `settlement_channel`).  

#### **Procedure for New Applications**
1. **Inspect checks A and B first** if `data_access == "none"` and `supplier_tier == "standard"`.  
2. **Check F** if `data_access != "none"` or `onsite_service == false` (to rule out prior inapplicability).  
3. **Submit report** with applicable checks, findings, and evidence IDs. Use `approve` unless a defective finding is detected.  

#### **Citations**
- **Check A**: Trajectory R16, step 3 (reward=1).  
- **Check B**: Trajectory R16, step 2 (reward=1).  
- **Check F**: Trajectory R16, step 1 (reward=0).  

#### **Unresolved Cases**
- No data to confirm if checks C, D, E, or F apply under other attribute combinations (e.g., `settlement_region == "overseas"`).  
- No evidence of how `onsite_service` interacts with other attributes for checks beyond F.  

This skill is provisional and requires further validation with additional trajectories.
