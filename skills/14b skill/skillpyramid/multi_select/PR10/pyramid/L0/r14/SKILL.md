---
name: multi-select-pr10-r14
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules (Based on Trajectory R14)
1. **Check C (Direct settlement documents)** is applicable when `settlement_channel` is **direct**.  
   - **Observation**: In trajectory R14, `settlement_channel` was "direct," and the check was successfully inspected with a reward of 1.  
   - **Evidence**: `observation.check_id: "C"`, `observation.reward: 1`, and `application.settlement_channel: "direct"`.  

2. **Checks A, B, D, E, F** are unresolved in this context.  
   - **Observation**: Trajectory R14 included successful inspections for checks A, B, and C, but no attributes were explicitly tied to their applicability. For example:  
     - **Check A** (Entity identity) was applied, but no attribute (e.g., `supplier_name`, `credential_name`) was explicitly linked to its requirement.  
     - **Check B** (Account ownership) was applied, but no attribute (e.g., `applicant_entity_id`, `account_owner_entity_id`) was tied to its requirement.  
   - **Unresolved Conditions**: No evidence rules out or confirms dependencies on attributes like `supplier_tier`, `data_access`, or `onsite_service` for these checks.  

---

#### Procedure for Applying Rules
1. **For Check C**:  
   - **Trigger**: If `settlement_channel` is "direct," inspect `C` using `inspect(application_id, "C")`.  
   - **Report**: Include `C` in the report if the inspection returns `finding: "consistent"` or `finding: "defective"`.  

2. **For Other Checks (A, B, D, E, F)**:  
   - **No Rule Confirmed**: No attributes are known to trigger these checks based on this single trajectory.  
   - **Action**: Inspect them if required by organizational policy or additional evidence from other trajectories.  

---

#### Unresolved Cases
- **Untested Possibilities**:  
  - Whether checks A/B depend on `supplier_tier` (e.g., "premium" vs. "standard").  
  - Whether checks D/E/F depend on `data_access` (e.g., "personal" vs. "none") or `onsite_service` (true/false).  
- **Evidence-Ruled-Out Cases**:  
  - None. This trajectory provides no data to rule out any condition for checks A, B, D, E, or F.  

---

#### Reporting
- **Decision**: If all applicable checks (e.g., C) are "consistent," submit `approve`. If any finding is "defective," submit `request_changes`.  
- **Example Report for R14**:  
  ```json
  {
    "checks": [
      {"check_id": "C", "finding": "consistent", "evidence_id": "V3"}
    ],
    "decision": "approve"
  }
  ```  

---

#### Notes
- This skill is provisional and based on **one trajectory**. Additional data is required to confirm or refute dependencies for checks A, B, D, E, and F.  
- **Cite**: Trajectory R14, steps 1–3 for check C's applicability.
