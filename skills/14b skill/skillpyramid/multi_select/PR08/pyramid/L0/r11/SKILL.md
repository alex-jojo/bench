---
name: multi-select-pr08-r11
description: |
  Provisional Skill: Supplier Application Review Policy (PR01_multi_v1)
---

### Provisional Skill: Supplier Application Review Policy (PR01_multi_v1)

#### **Applicability Rules for Checks**
Based on trajectory **R11** (task T14), the following conditions establish check applicability:

1. **Check C: Direct settlement documents**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In R11, `settlement_channel` was "direct" (step 2), and the check was rewarded with `1`. This aligns with the check's purpose of validating direct payment documentation.  
   - **Evidence**: `evidence_id` V2, `material_handle` M3.

2. **Check A: Entity identity**  
   - **Observation**: Inspected in R11 (step 3) and rewarded `1`, but no explicit attribute conditions were recorded.  
   - **Unresolved**: The rule for this check is not yet determined. It may depend on attributes like `supplier_name` or `data_access`, but further data is needed.  

3. **Check B: Account ownership**  
   - **Observation**: Inspected in R11 (step 1) and rewarded `1`, but no attribute conditions were recorded.  
   - **Unresolved**: The rule for this check is not yet determined. It may relate to `supplier_tier` or `data_access`, but further data is needed.  

4. **Checks D, E, F**  
   - **No evidence**: These checks were not inspected in R11. Their applicability conditions remain unresolved.  

---

#### **Policy Constraints**
- Each check depends on **at most two** of the five public attributes:  
  `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.  
- **No attribute-based rule** can be confirmed for checks A, B, D, E, or F based on this trajectory.  
- **Check C** is confirmed to depend on `settlement_channel`.  

---

#### **Procedure for Applying Rules**
1. **Inspect checks** based on observed attributes:  
   - Always inspect **Check C** if `settlement_channel` is **direct**.  
   - For other checks (A, B, D, E, F), **inspect if unresolved conditions apply** (e.g., if `onsite_service` is true for F, or `data_access` is personal for E).  
2. **Submit report** with findings and evidence IDs from successful inspections.  
3. **Decision**:  
   - Use `approve` if all applicable checks are "consistent".  
   - Use `request_changes` if any applicable check is "defective".  

---

#### **Unresolved Cases**
- **Check A**: Requires additional data to determine dependency (e.g., on `supplier_name` or `data_access`).  
- **Check B**: Requires additional data to determine dependency (e.g., on `supplier_tier` or `account_owner_entity_id`).  
- **Checks D, E, F**: No evidence in this trajectory; need further inspections to infer rules.  

**Cite**: Trajectory R11 (steps 1–4), reward annotations, and material handles M1–M6.
