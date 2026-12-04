---
name: multi-select-pr05-r05
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules Inferred from Trajectory R05**
Based on the inspection outcomes and attributes of application `P1` (settlement_region: domestic, settlement_channel: platform, data_access: anonymous, onsite_service: true, supplier_tier: standard), the following rules are provisionally established:

1. **Check D (Platform payment authorization)**  
   - **Applies when**: `settlement_channel` is **platform**.  
   - **Evidence**: Observed in trajectory R05 (step 1), where `settlement_channel: platform` triggered a valid inspection with reward=1.  
   - **Unresolved**: No evidence yet for `settlement_channel: direct` (check C not inspected here).

2. **Check F (Onsite staff credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Evidence**: Observed in trajectory R05 (step 4), where `onsite_service: true` triggered a valid inspection with reward=1.  
   - **Unresolved**: No evidence for `onsite_service: false` (unknown if check is skipped in that case).

3. **Check C (Direct settlement documents)**  
   - **Applies when**: `settlement_channel` is **direct**.  
   - **Evidence**: Not inspected in R05 (settlement_channel: platform), but this trajectory does not rule out the condition.  
   - **Unresolved**: No direct evidence for `settlement_channel: direct` (requires additional data).

4. **Check E (Data processing terms)**  
   - **Applies when**: `data_access` is **personal**.  
   - **Evidence**: Not inspected in R05 (data_access: anonymous), but this trajectory does not rule out the condition.  
   - **Unresolved**: No direct evidence for `data_access: personal` (requires additional data).

5. **Check A (Entity identity)**  
   - **Unresolved**: No attribute dependency identified. Inspected in R05 (reward=1), but no attributes directly tied to its applicability.  
   - **Possibility**: May always apply or depend on attributes not observed (e.g., credential validity).  

6. **Check B (Account ownership)**  
   - **Unresolved**: No attribute dependency identified. Inspected in R05 (reward=1), but no attributes directly tied to its applicability.  
   - **Possibility**: May always apply or depend on attributes not observed (e.g., entity ID matching).

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:  
   - If `settlement_channel: platform`, inspect **D**.  
   - If `onsite_service: true`, inspect **F**.  
   - If `settlement_channel: direct`, inspect **C**.  
   - If `data_access: personal`, inspect **E**.  

2. **Always inspect A and B** unless evidence rules them out (unconfirmed).  

3. **Submit report**:  
   - Include findings and evidence IDs for all applicable checks.  
   - Use `approve` if all findings are consistent; `request_changes` if any defective material is found.  

---

#### **Unresolved Cases**
- **Check A and B**: No attribute dependency confirmed. Requires additional trajectories to determine if they are always required or conditional.  
- **Check C and E**: No evidence for `settlement_channel: direct` or `data_access: personal` in this trajectory.  

**Cite**: Trajectory R05 (steps 1–5) for observed conditions and rewards.
