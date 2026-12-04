---
name: multi-select-pr10-r20
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Check F: Onsite Staff Credentials**
- **Applicability Rule**: Required when `onsite_service` is **true**.
- **Observation**: In trajectory R20 (step 1), `onsite_service` was `true`, and check F was successfully applied with a reward of 1. The finding was "consistent," indicating the rule holds under this condition.
- **Evidence**: `evidence_id: V1`, `material_handle: M6`.

#### **Unresolved Cases**
- **Checks A, B, C, D, E**: Insufficient data from the provided trajectory to determine their applicability rules. These checks were either not inspected or their outcomes do not clearly map to the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).

#### **Policy Constraints**
- Each check must depend on **at most two attributes**. For example:
  - **Check F** depends on `onsite_service`.
  - **Check C** (Direct settlement documents) might depend on `settlement_channel` (e.g., required if `settlement_channel` is `direct`).
  - **Check E** (Data processing terms) might depend on `data_access` (e.g., required if `data_access` is `personal` or `anonymous`).
- **No attribute combinations** were observed in this trajectory to confirm these hypotheses.

#### **Procedure for New Applications**
1. **Check F**: Always inspect if `onsite_service` is `true`. Use `inspect(application_id, "F")` and include findings in the report.
2. **Other Checks**: 
   - For checks A, B, C, D, E, **inspect all** unless prior evidence rules them out (e.g., if `settlement_channel` is `platform`, skip check C).
   - If a check is **not inspected**, it must be omitted from the report.
3. **Decision**: 
   - Submit `approve` only if all applicable checks are "consistent".
   - Use `request_changes` if any defective finding is observed (e.g., "inconsistent" or "defective material").

#### **Caveats**
- A single trajectory cannot establish universal rules. For example, check A might be required for all applications, but this is unconfirmed.
- **Do not assume** checks are always required or never required based on this data alone.

---

**Trajectory Reference**:  
- **R20**: Check F applied when `onsite_service: true` (step 1, reward 1).  
- **No other checks** were validated in this trajectory.
