---
name: multi-select-pr12-r11
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules  
**Based on Trajectory R11 (Application P1)**  

#### **Applicability Rules Derived from Observations**  
1. **Check A (Entity Identity)**  
   - **Applicable when**: `supplier_tier == "premium"`  
   - **Evidence**: In R11, check A was rewarded (reward=1) for application P1, where `supplier_tier` is "premium".  
   - **Unresolved**: No data to confirm if this rule holds for other tiers (e.g., "standard").  

2. **Check B (Account Ownership)**  
   - **Applicable when**: `supplier_tier == "premium"`  
   - **Evidence**: Check B was rewarded (reward=1) for P1, matching the "premium" tier.  
   - **Unresolved**: No data to confirm if this rule holds for other tiers.  

3. **Check E (Data Processing Terms)**  
   - **Applicable when**: `data_access == "personal"`  
   - **Evidence**: Check E was rewarded (reward=1) for P1, where `data_access` is "personal".  
   - **Unresolved**: Could also depend on `supplier_tier` (e.g., "premium"), but no evidence here.  

4. **Check F (Onsite Staff Credentials)**  
   - **Applicable when**: `onsite_service == true`  
   - **Evidence**: Check F was rewarded (reward=1) for P1, where `onsite_service` is true.  
   - **Unresolved**: No data to confirm if this rule holds for `onsite_service == false`.  

#### **Untested Possibilities**  
- **Checks C (Direct Settlement Documents)** and **D (Platform Payment Authorization)**:  
  - Not inspected in this trajectory. Their applicability depends on attributes like `settlement_channel` (e.g., "platform" for D) or `settlement_region` (e.g., "overseas"), but no evidence is provided.  

#### **Rules Ruled Out in This Case**  
- **Check A, B, E, F** are applicable in this case, but their rules are provisional.  
- **Check C and D** are untested; their conditions cannot be inferred from this single example.  

#### **Procedure for Applying Rules**  
1. **Inspect applicable checks** based on the derived rules:  
   - For `supplier_tier == "premium"`, inspect A, B, and E.  
   - For `onsite_service == true`, inspect F.  
   - For `data_access == "personal"`, inspect E.  
2. **Submit a report** with findings and evidence IDs. If any finding is defective (e.g., F's "onsite_qualification_invalid"), use `request_changes`.  
3. **Unresolved cases**: For checks C and D, inspect them if their conditions (e.g., `settlement_channel == "platform"`) are met in future applications.  

#### **Citations**  
- **Check A**: Step 2, reward=1 (R11).  
- **Check B**: Step 3, reward=1 (R11).  
- **Check E**: Step 1, reward=1 (R11).  
- **Check F**: Step 4, reward=1 (R11).  

**Note**: This skill is provisional and requires validation with additional trajectories to confirm general rules.
