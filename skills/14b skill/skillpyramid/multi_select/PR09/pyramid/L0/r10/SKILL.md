---
name: multi-select-pr09-r10
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules**
Based on the observations from trajectory **R10**, the following rules are inferred for each check:

1. **Check A: Entity identity**  
   - **Applicable when**: Always required (no conditions observed to exclude it).  
   - **Evidence**: Inspected and rewarded (1) in this case.  
   - **Unresolved**: No evidence of inapplicability.  

2. **Check B: Account ownership**  
   - **Applicable when**: `data_access` is **personal**.  
   - **Evidence**: Inspected and rewarded (1) here (`data_access: personal`).  
   - **Unresolved**: No data on whether it applies for `data_access: anonymous` or `none`.  

3. **Check C: Direct settlement documents**  
   - **Applicable when**: `settlement_channel` is **direct**.  
   - **Evidence**: Inspected and rewarded (1) here (`settlement_channel: direct`).  
   - **Unresolved**: No data on whether it applies for `platform`.  

4. **Check D: Platform payment authorization**  
   - **Applicable when**: `settlement_channel` is **platform**.  
   - **Evidence**: Not inspected in this case (`settlement_channel: direct`).  
   - **Unresolved**: No direct evidence; inferred from the absence of checks for `platform`.  

5. **Check E: Data processing terms**  
   - **Applicable when**: `data_access` is **personal**.  
   - **Evidence**: Inspected and rewarded (1) here (`data_access: personal`).  
   - **Unresolved**: No data on whether it applies for `anonymous` or `none`.  

6. **Check F: Onsite staff credentials**  
   - **Applicable when**: `onsite_service` is **true**.  
   - **Evidence**: Inspected and rewarded (1) here (`onsite_service: true`).  
   - **Unresolved**: No data on whether it applies for `onsite_service: false`.  

---

#### **Procedure for Applying Rules**
1. **Identify attributes** of the current application: `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  
2. **Select checks** based on the above rules:  
   - Always include **Check A**.  
   - Include **Check B** and **E** if `data_access: personal`.  
   - Include **Check C** if `settlement_channel: direct`.  
   - Include **Check D** if `settlement_channel: platform`.  
   - Include **Check F** if `onsite_service: true`.  
3. **Inspect each applicable check** using the `inspect` tool.  
4. **Compile findings** and evidence IDs from successful inspections.  
5. **Submit report** with:  
   - All applicable checks (with findings and evidence IDs).  
   - Decision: `request_changes` if any finding is defective; otherwise, `approve`.  

---

#### **Unresolved Cases**
- **Check A**: No conditions observed to determine when it is inapplicable.  
- **Check D**: Not tested in this trajectory; inferred to depend on `settlement_channel: platform`.  
- **Check B/E/F**: No data on applicability for non-observed attribute values (e.g., `data_access: anonymous`, `onsite_service: false`).  

#### **Citations**
- Trajectory **R10** (steps 1–6): All checks except D were inspected, with rewards and findings tied to the application's attributes.  
- **Observation.reward**: 1 for checks A, B, C, E, F (first valid inspection).  

This skill is provisional and must be validated against additional trajectories to confirm rules and resolve ambiguities.
