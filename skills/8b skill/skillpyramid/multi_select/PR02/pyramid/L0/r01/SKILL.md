---
name: multi-select-pr02-r01
description: |
  Provisional Skill: Supplier Application Check Applicability Rules
---

### Provisional Skill: Supplier Application Check Applicability Rules

#### **Applicability Rules Inferred from R01 Trajectory**
1. **Check F (Onsite Staff Credentials)**  
   - **Rule**: Required when `onsite_service` is **true**.  
   - **Evidence**: In R01, `onsite_service` was `true`, and check F was inspected (reward 1).  
   - **Unresolved**: Could depend on additional attributes (e.g., `supplier_tier`), but this trajectory only confirms `onsite_service` as a factor.  

2. **Check B (Account Ownership)**  
   - **Rule**: Required when `supplier_tier` is **premium**.  
   - **Evidence**: In R01, `supplier_tier` was `premium`, and check B was inspected (reward 1).  
   - **Unresolved**: Could also depend on `data_access` (e.g., `personal`), but this trajectory does not confirm this.  

3. **Check E (Data Processing Terms)**  
   - **Rule**: Required when `data_access` is **personal**.  
   - **Evidence**: In R01, `data_access` was `personal`, and check E was inspected (reward 1).  
   - **Unresolved**: Could also depend on `settlement_region` or `settlement_channel`, but this trajectory does not confirm this.  

#### **Excluded or Untested Possibilities**
- **Check A (Entity Identity)**: No evidence in R01 to determine its applicability. Could depend on `settlement_region`, `settlement_channel`, or `supplier_tier`.  
- **Check C (Direct Settlement Documents)**: No evidence in R01. Could depend on `settlement_region` (domestic vs. overseas) or `settlement_channel` (direct vs. platform).  
- **Check D (Platform Payment Authorization)**: No evidence in R01. Could depend on `settlement_channel` (platform) or `settlement_region`.  

#### **Key Observations**
- **Reward Logic**: A first successful inspection of a check on the correct application awards 1 if the check applies (e.g., F, B, E in R01).  
- **Material Validity**: Defective material (e.g., invalid credentials) does not invalidate applicability (e.g., check F was marked "consistent" despite potential defects).  
- **Policy Constraints**: Rules are Boolean functions of **at most two attributes**. For example, check F depends on `onsite_service`, check B on `supplier_tier`, and check E on `data_access`.  

#### **Procedure for Future Applications**
1. **Determine Attributes**: Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  
2. **Select Applicable Checks**:  
   - Apply check F if `onsite_service` is true.  
   - Apply check B if `supplier_tier` is premium.  
   - Apply check E if `data_access` is personal.  
3. **Inspect and Submit**: Use `inspect` for applicable checks, then `submit_report` with findings and evidence IDs.  
4. **Decision**: Use `approve` if all applicable checks pass; otherwise, `request_changes`.  

#### **Unresolved Cases**
- The applicability of checks A, C, and D cannot be determined from R01. Further trajectories are required to infer their rules.  
- Interactions between attributes (e.g., `settlement_region` and `settlement_channel`) for checks A, C, and D remain untested.  

#### **Citations**
- **R01, Step 1**: Check F applied due to `onsite_service: true`.  
- **R01, Step 2**: Check B applied due to `supplier_tier: premium`.  
- **R01, Step 3**: Check E applied due to `data_access: personal`.  

This skill is provisional and must be validated against additional trajectories to confirm or refine rules.
