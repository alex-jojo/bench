---
name: multi-select-pr01-r14
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Inferred from Trajectory R14)**

1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Observation**: In trajectory R14, `onsite_service: true` triggered a successful inspection with reward `1` (evidence: `V2`).  
   - **Unresolved**: No data on whether this rule holds for `onsite_service: false`.

2. **Check D (Platform Payment Authorization)**  
   - **Does not apply when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R14, `settlement_channel: direct` resulted in reward `0` (evidence: `V3`).  
   - **Unresolved**: No data on whether this check applies when `settlement_channel: platform`.

3. **Check A (Entity Identity)**  
   - **Applies in this case**, but **no attributes** directly link to its applicability.  
   - **Observation**: Reward `1` (evidence: `V1`) for `supplier_name: S1` matching `credential_name: S1`.  
   - **Unresolved**: No clear dependency on attributes like `supplier_tier` or `settlement_region`.

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - Always inspect **Check F** if `onsite_service: true`.  
   - Always skip **Check D** if `settlement_channel: direct`.  
   - For **Check A**, inspect if entity identity verification is explicitly required (no attribute-based rule confirmed).  

2. **Submit Report**:  
   - Include only checks with confirmed applicability (e.g., Check F in this case).  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding**, submit `request_changes`.  

#### **Unresolved Cases**
- **Check A**: No attribute-based rule confirmed. Requires more data.  
- **Check B, C, E**: No observations in this trajectory.  
- **Check D**: Only confirmed inapplicability for `settlement_channel: direct`; need data for `platform`.  

#### **Citations**
- Trajectory R14:  
  - Check F: Step 2 (reward `1`, evidence `V2`).  
  - Check D: Step 3 (reward `0`, evidence `V3`).  
  - Check A: Step 1 (reward `1`, evidence `V1`).  

This skill preserves alternative explanations and avoids overgeneralization. Apply with caution and validate against additional data.
