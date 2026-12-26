---
name: multi-select-pr04-r08
description: |
  Provisional Skill for Supplier Review Checks with Applicability Logic
---

### Provisional Skill for Supplier Review Checks with Applicability Logic

#### **Applicability Rules Inferred from Trajectory R08**
1. **Check F (Onsite staff credentials)** is **required when `onsite_service` is true**.  
   - Observed in trajectory R08: `onsite_service: true` → Check F was inspected and marked "consistent".  
   - **Evidence**: Step 2, `observation.facts` confirmed valid onsite staff credentials.  
   - **Unresolved**: No evidence yet for when `onsite_service: false` (e.g., whether Check F is skipped or still required).

2. **Check A (Entity identity)** and **Check B (Account ownership)** were applied in this case, but their conditions are **not yet determined** due to limited data.  
   - **Observation**: Both checks passed (`finding: consistent`) even though `data_access: none`, suggesting they may not depend on this attribute.  
   - **Unresolved**: No other trajectories to distinguish their dependency on attributes like `supplier_tier` or `settlement_region`.

3. **Checks C, D, E** were not inspected in this trajectory.  
   - **Unresolved**: No evidence to infer their conditions. For example:  
     - **Check C** (Direct settlement documents) might depend on `settlement_channel: direct`, but this was not tested.  
     - **Check D** (Platform payment authorization) might depend on `settlement_channel: platform`, but this was not tested.  
     - **Check E** (Data processing terms) might depend on `data_access: personal` or `anonymous`, but this was not tested.

#### **Procedure for Applying Rules**
1. [reuse skill: determine-check-applicability-based-on-attributes | when: before inspecting checks | provides: list of applicable check IDs]
2. For each check in the output list from the reused skill:
   - If Check F is included, use `inspect(P1, F)` and include the result in the report.
   - If Check A or B are included, inspect them as per the original workflow.
   - If Checks C, D, or E are included, inspect them as per the original workflow.
3. Submit the report with findings for applicable checks. If all inspected checks are "consistent", decide `approve`.  

#### **Unresolved Cases**
- **Check A/B**: Need additional trajectories to determine if they depend on `supplier_tier: premium` or other attributes.  
- **Checks C/D/E**: Require testing in other scenarios (e.g., `settlement_channel: platform`, `data_access: personal`) to infer their conditions.  

#### **Citations**
- Trajectory R08, steps 1–4: Confirmed Check F's applicability when `onsite_service: true`.  
- No other trajectories provided for other checks.  

This skill is provisional and must be refined with further data.
