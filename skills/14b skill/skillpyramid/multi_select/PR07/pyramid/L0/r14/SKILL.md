---
name: multi-select-pr07-r14
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Trajectory R14)
1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel == "platform"`  
   - **Observation**: In R14, the check was applied (`settlement_channel: platform`) and found consistent.  
   - **Unresolved**: No evidence of inapplicability when `settlement_channel` is not platform.  

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service == true`  
   - **Observation**: In R14, the check was applied (`onsite_service: true`) and found consistent.  
   - **Unresolved**: No evidence for cases where `onsite_service` is false.  

3. **Check B (Account ownership)**  
   - **Applies when**: `supplier_tier == "premium"`  
   - **Observation**: In R14, the check was applied (`supplier_tier: premium`) and found consistent.  
   - **Unresolved**: No evidence for `supplier_tier == "standard"`.  

4. **Check A (Entity identity)**  
   - **Applies always** (no attributes observed to trigger it).  
   - **Observation**: Applied in R14 regardless of attributes.  
   - **Unresolved**: Cannot confirm dependency on attributes; may be a fixed requirement.  

5. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel == "direct"`  
   - **Observation**: Not tested in R14 (`settlement_channel: platform`).  
   - **Unresolved**: No evidence of applicability or inapplicability.  

6. **Check E (Data processing terms)**  
   - **Applies when**: `data_access != "none"`  
   - **Observation**: Not tested in R14 (`data_access: none`).  
   - **Unresolved**: No evidence for `data_access: anonymous` or `personal`.  

---

#### Procedure for Future Applications
1. **Inspect checks based on attributes**:  
   - Use the above rules to determine which checks to inspect.  
   - Example: If `onsite_service: true`, inspect **F**.  

2. **Submit report**:  
   - Include only checks with confirmed applicability (based on attributes).  
   - Use findings and evidence IDs from inspections.  
   - Decision: `approve` if all applicable checks are consistent; `request_changes` if any defective.  

3. **Handle unresolved cases**:  
   - For untested conditions (e.g., `data_access: personal`), inspect the check to confirm applicability.  

---

#### Key Notes
- **Evidence from R14**: Confirms rules for checks D, F, and B.  
- **Unproven assumptions**: Rules for A, C, E are tentative and require further testing.  
- **No attribute overlaps**: Each check depends on distinct attributes (e.g., `settlement_channel` for C/D, `onsite_service` for F).  

This skill is provisional and must be validated with additional trajectories.
