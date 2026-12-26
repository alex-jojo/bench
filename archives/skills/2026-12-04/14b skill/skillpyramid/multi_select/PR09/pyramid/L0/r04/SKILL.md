---
name: multi-select-pr09-r04
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Check Applicability Rules (Based on Trajectory R04)**

1. **Check F: Onsite Staff Credentials**  
   - **Observation**: Applied when `onsite_service: true` (reward: 1).  
   - **Rule**: Required if `onsite_service: true`.  
   - **Evidence**: Trajectory R04, step 1.  
   - **Unresolved**: No data on whether this rule applies when `onsite_service: false`.

2. **Check A: Entity Identity**  
   - **Observation**: Applied with reward: 1 despite `data_access: none`.  
   - **Rule**: Likely required when `onsite_service: true` (same as Check F).  
   - **Evidence**: Trajectory R04, step 3.  
   - **Unresolved**: No data to confirm if `data_access` or `supplier_tier` influence this check.

3. **Check B: Account Ownership**  
   - **Observation**: Applied with reward: 1 when `data_access: none`.  
   - **Rule**: Possibly required if `data_access: none`.  
   - **Evidence**: Trajectory R04, step 4.  
   - **Unresolved**: No data to confirm if this applies to other `data_access` values.

4. **Check C: Direct Settlement Documents**  
   - **Observation**: Reward: 0 when `settlement_channel: direct` and `settlement_region: overseas`.  
   - **Rule**: Likely not required if `settlement_region: overseas` (even with `settlement_channel: direct`).  
   - **Evidence**: Trajectory R04, step 2.  
   - **Unresolved**: No data to confirm if this applies when `settlement_region: domestic`.

5. **Checks D and E**  
   - **Observation**: Not inspected in this trajectory.  
   - **Unresolved**: No data to infer applicability rules.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on observed conditions**:
   - For `onsite_service: true`, inspect **Check A**, **Check F**.
   - For `data_access: none`, inspect **Check B**.
   - For `settlement_channel: direct` and `settlement_region: domestic`, inspect **Check C**.
2. **Submit report**:
   - Include findings for all applicable checks.
   - Use `request_changes` if any finding is defective (e.g., Check A in R04 had `subject_identity_mismatch`).
   - Reserve final call for `submit_report`.

---

#### **Key Notes**
- **Single-example limitations**: Rules are provisional and not generalizable (e.g., Check A's reward: 1 under `data_access: none` and `onsite_service: true` may not hold universally).
- **Untested possibilities**: Check C may apply under `settlement_region: domestic` (unconfirmed). Checks D and E require further data.
- **Material validity**: A defective finding (e.g., Check A's mismatch) can still earn a reward: 1 if the check applies.
