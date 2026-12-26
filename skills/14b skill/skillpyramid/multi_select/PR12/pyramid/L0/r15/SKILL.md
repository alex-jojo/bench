---
name: multi-select-pr12-r15
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules from Trajectory R15 (T18)**
**Observations** establish the following conditions for check applicability based on the recorded attributes and first successful inspection rewards:

1. **Check F (Onsite Staff Credentials)**  
   - **Applies when**: `onsite_service` is **true**.  
   - **Evidence**: In this case, `onsite_service: true` triggered the inspection, and the reward was `1`.  
   - **Finding**: The credential was invalid (`qualification_valid: false`), but the check itself was required due to `onsite_service`.

2. **Check A (Entity Identity)**  
   - **Possible condition**: May apply when `settlement_region` is **overseas** (as in this case) and/or `settlement_channel` is **platform**.  
   - **Observation**: Reward `1` was given, but no explicit attribute linkage is confirmed. Further data is needed to distinguish between `settlement_region`, `settlement_channel`, or other attributes.

3. **Check B (Account Ownership)**  
   - **Possible condition**: May apply when `settlement_channel` is **platform** (as in this case).  
   - **Observation**: Reward `1` was given, but no explicit attribute linkage is confirmed. Further data is needed to isolate dependencies.

4. **Check E (Data Processing Terms)**  
   - **Possible condition**: May apply when `data_access` is **anonymous** (as in this case).  
   - **Observation**: Reward `1` was given, but no explicit attribute linkage is confirmed. Further data is needed to determine if this depends on `data_access` or other attributes.

5. **Check C (Direct Settlement Documents)**  
   - **Unobserved**: Not inspected in this trajectory. No evidence to infer applicability rules.  
   - **Untested possibility**: Could depend on `settlement_region` or `settlement_channel`, but this remains unresolved.

6. **Check D (Platform Payment Authorization)**  
   - **Unobserved**: Not inspected in this trajectory. No evidence to infer applicability rules.  
   - **Untested possibility**: Could depend on `settlement_channel: platform`, but this is speculative.

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:
   - **Always inspect Check F** if `onsite_service: true`.
   - **Inspect Check E** if `data_access` is **anonymous** or **personal** (tentative).
   - **Inspect Check A** if `settlement_region: overseas` and/or `settlement_channel: platform` (tentative).
   - **Inspect Check B** if `settlement_channel: platform` (tentative).
   - **Skip Checks C and D** unless further evidence links them to attributes.

2. **Submit report**:
   - Include **only applicable checks** with their findings and evidence IDs.
   - Use **`request_changes`** if any finding is defective (e.g., Check F’s `onsite_qualification_invalid`).
   - **Do not assume** applicability for unobserved checks (C, D) unless new evidence emerges.

---

#### **Unresolved Cases**
- **Check A, B, E**: Require more trajectories to confirm dependencies on attributes like `settlement_region`, `settlement_channel`, or `data_access`.
- **Check C, D**: No evidence in this trajectory; cannot rule out or confirm applicability rules.
- **Supplier_tier**: Not linked to any check in this example; its role remains unresolved.

---

#### **Citations**
- Trajectory **R15 (T18)**, steps 1–5: Observations for checks A, B, E, F.  
- **Reward logic**: First successful inspection of a check earns `1` if applicable, `0` if not. Defective material (e.g., Check F’s invalid credential) still earns `1` for process completion.
