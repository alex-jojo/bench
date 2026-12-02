---
name: multi-select-pr03-r01
description: |
  Provisional Skill: Supplier Application Review Rules
---

### Provisional Skill: Supplier Application Review Rules

#### **Applicability Rules Derived from Observations**
1. **Check A (Entity Identity)**  
   - **Applies when**: `supplier_tier` is `premium`.  
   - **Evidence**: In trajectory R01, check A was inspected (reward 1) for a premium-tier application. The finding was consistent, indicating the rule holds here.  
   - **Untested Possibility**: Could this apply to non-premium tiers? No evidence is provided to confirm or rule this out.

2. **Check B (Account Ownership)**  
   - **Applies when**: `data_access` is `none`.  
   - **Evidence**: In trajectory R01, check B was inspected (reward 1) for an application with `data_access` set to `none`. The finding was consistent.  
   - **Untested Possibility**: Could this apply to other data access levels (e.g., `anonymous`)? No evidence is provided.

3. **Check D (Platform Payment Authorization)**  
   - **Does not apply when**: `settlement_channel` is `direct`.  
   - **Evidence**: In trajectory R01, check D was inspected (reward 0) for a direct-channel application. The reward indicates inapplicability.  
   - **Untested Possibility**: Could this apply to non-direct channels (e.g., `platform`)? No evidence is provided to confirm.

#### **Unresolved Cases**
- **Check C (Direct Settlement Documents)**: No inspection was performed in trajectory R01. Applicability depends on `settlement_channel` and `settlement_region` (likely), but no data is available to infer rules.  
- **Check E (Data Processing Terms)**: No inspection was performed. Applicability may depend on `data_access` or `supplier_tier`, but no evidence is provided.  
- **Check F (Onsite Staff Credentials)**: No inspection was performed. Applicability depends on `onsite_service` (likely), but no evidence is provided.  

#### **Procedure for Applying Rules**
1. **Check Applicability**:  
   - For **Check A**, verify `supplier_tier == "premium"`.  
   - For **Check B**, verify `data_access == "none"`.  
   - For **Check D**, verify `settlement_channel != "direct"` (i.e., `platform`).  
   - For other checks (C, E, F), inspect only if their conditions are met based on unresolved attributes.  

2. **Submit Report**:  
   - Include all applicable checks with their findings and evidence IDs from the current episode.  
   - Use `approve` if all applicable checks pass; otherwise, use `request_changes`.  

#### **Citations**
- **Check A**: Trajectory R01, step 1 (reward 1).  
- **Check B**: Trajectory R01, step 2 (reward 1).  
- **Check D**: Trajectory R01, step 3 (reward 0).  

This skill is provisional and must be validated against additional data for unresolved checks.
