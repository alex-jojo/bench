---
name: multi-select-pr01-r04
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Observed Applicability Rules**
Based on trajectory **R04** (application `P1` with attributes: `settlement_region=overseas`, `settlement_channel=direct`, `data_access=none`, `onsite_service=true`, `supplier_tier=standard`), the following checks were confirmed applicable with **reward=1** during their first valid inspection:

1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel=direct`  
   - **Evidence**: Inspected successfully with `finding=consistent` and `evidence_id=V1`.  
   - **Observation**: The check is triggered by the `settlement_channel` attribute being "direct".

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service=true`  
   - **Evidence**: Inspected successfully with `finding=consistent` and `evidence_id=V3`.  
   - **Observation**: The check is triggered by the `onsite_service` attribute being "true".

3. **Check A (Entity identity)**  
   - **Applies when**: **Unresolved**.  
   - **Observation**: The check was applicable in this case (reward=1), but no attributes were explicitly tied to its requirement. It may depend on other factors (e.g., credential validity, entity ID matching) not captured by the public attributes. Further data is needed.

---

#### **Untested Possibilities**
- **Check B (Account ownership)**: Not inspected in this trajectory. Could depend on `supplier_tier` or `data_access`, but no evidence is available.  
- **Check D (Platform payment authorization)**: Not inspected. May relate to `settlement_channel=platform` or `supplier_tier`, but this case used `settlement_channel=direct`.  
- **Check E (Data processing terms)**: Not inspected. Could depend on `data_access=personal` or `supplier_tier`, but this case had `data_access=none`.

---

#### **Evidence-Ruled-Out Scenarios**
- **Check B, D, E**: No evidence from this trajectory indicates they are required for the given attributes. However, this does not rule out their applicability in other cases with different attribute combinations (e.g., `settlement_channel=platform`, `data_access=personal`).

---

#### **Procedure for Future Applications**
1. **Inspect checks based on attributes**:  
   - If `settlement_channel=direct`, inspect **Check C**.  
   - If `onsite_service=true`, inspect **Check F**.  
   - For other checks (A, B, D, E), inspect only if attributes suggest relevance (e.g., `data_access=personal` for E, `supplier_tier=premium` for B/D).  

2. **Report only applicable checks**:  
   - Include findings and evidence IDs from successful inspections.  
   - Use `decision=approve` if all applicable checks are consistent; `request_changes` if any defective findings are present.  

3. **Reserve calls**: Ensure at least one call remains for final submission.

---

#### **Unresolved Conditions**
- **Check A**: Requires further data to determine dependency on public attributes.  
- **Checks B, D, E**: Need additional trajectories to infer conditions.  

**Cite**: Trajectory **R04**, steps 1 (C), 2 (A), 3 (F).
