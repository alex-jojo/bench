---
name: multi-select-pr12-r17
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Inferred from Trajectory R17**
1. **Check A (Entity Identity)**  
   - **Applicable When**: `supplier_tier == "premium"`  
   - **Observation**: In trajectory R17, check A was inspected and found applicable (reward 1) for a premium-tier supplier. The applicant's name matched the credential.  
   - **Untested Possibility**: Could this check also apply to standard-tier suppliers? No evidence in R17.  
   - **Ruled Out**: Not applicable if `supplier_tier == "standard"` (no data to confirm).  

2. **Check B (Account Ownership)**  
   - **Applicable When**: `supplier_tier == "premium"`  
   - **Observation**: Check B was inspected and applicable (reward 1) for a premium-tier supplier. The applicant's entity ID matched the account owner's.  
   - **Untested Possibility**: Could this depend on `settlement_region` or `settlement_channel`? No evidence in R17.  
   - **Ruled Out**: Not applicable if `supplier_tier == "standard"` (no data to confirm).  

3. **Check F (Onsite Staff Credentials)**  
   - **Applicable When**: `onsite_service == true`  
   - **Observation**: Check F was inspected and applicable (reward 1) for a supplier with `onsite_service == true`. Staff credentials were valid.  
   - **Untested Possibility**: Could this depend on `data_access` or `settlement_channel`? No evidence in R17.  
   - **Ruled Out**: Not applicable if `onsite_service == false` (no data to confirm).  

#### **Unresolved Cases**
- **Checks C, D, E**: Not inspected in trajectory R17. Their applicability depends on other attributes (e.g., `settlement_region`, `data_access`, or `settlement_channel`), but no evidence is provided.  
- **Generalization**: Rules derived from R17 are provisional. A single example cannot establish "always" or "never" rules. For instance, check A might apply to non-premium tiers in other cases.  

#### **Procedure for Applying Rules**
1. **Check Applicability**:  
   - For **Check A**, inspect if `supplier_tier == "premium"`.  
   - For **Check B**, inspect if `supplier_tier == "premium"`.  
   - For **Check F**, inspect if `onsite_service == true`.  
2. **Submit Report**: Include all applicable checks with findings and evidence IDs. Use `approve` if all findings are consistent; otherwise, request changes.  

#### **Citations**
- **Trajectory R17**:  
  - Check A: Step 2 (reward 1).  
  - Check B: Step 1 (reward 1).  
  - Check F: Step 3 (reward 1).  
- **Unresolved**: No data for checks C, D, E or alternative conditions.  

This skill preserves alternative explanations and distinguishes between observed rules and untested possibilities.
