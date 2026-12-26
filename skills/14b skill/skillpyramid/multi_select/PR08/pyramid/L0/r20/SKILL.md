---
name: multi-select-pr08-r20
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Identified from Trajectory R20**
1. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R20, `settlement_channel` was "direct", and the check was marked applicable (reward=1).  
   - **Evidence**: `observation.facts` confirmed valid document details for a direct settlement.  
   - **Unresolved**: No evidence for other `settlement_channel` values (e.g., "platform").  

2. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal** or **anonymous**.  
   - **Observation**: In trajectory R20, `data_access` was "personal", and the check was applicable (reward=1).  
   - **Evidence**: `observation.facts` confirmed presence of required terms.  
   - **Unresolved**: No data on whether "none" data_access would exclude this check.  

3. **Checks A, B, D, F**  
   - **Unresolved**: No conditions can be inferred from this trajectory.  
     - **Check A (Entity identity)**: Applicable in this case, but no attribute link is evident.  
     - **Check B (Account ownership)**: Applicable here, but no attribute dependency is clear.  
     - **Check D (Platform payment authorization)**: Not inspected in this trajectory.  
     - **Check F (Onsite staff credentials)**: Not inspected here (`onsite_service` was false, but no rule confirmed).  

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on observed attributes**:  
   - For `settlement_channel` = **direct**, inspect **Check C**.  
   - For `data_access` = **personal** or **anonymous**, inspect **Check E**.  
   - For other checks (A, B, D, F), **no rules are confirmed** from this trajectory.  

2. **Submit report**:  
   - Include only checks with confirmed applicability (e.g., C and E in this case).  
   - Use findings and evidence IDs from successful inspections.  
   - Decision: **approve** if all applicable checks are consistent; **request_changes** if any defective findings are found.  

---

#### **Limitations and Unresolved Cases**
- **Single-episode bias**: Only one trajectory is available, so rules are provisional.  
- **Unobserved conditions**:  
  - Check A/B applicability for different entity IDs or names.  
  - Check D/F applicability for `settlement_channel` = "platform" or `onsite_service` = true.  
  - Check E for `data_access` = "none".  

**Cite**: Trajectory R20, steps 1–4 (checks A, B, C, E).
