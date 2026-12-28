---
name: multi-select-pr03-r15
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

**Applicability Rules for Each Check:**

1. **Check A (Entity Identity):**  
   - **Always required** regardless of attributes.  
   - **Observation:** Applied in the trajectory (reward: 1), found consistent.  
   - **Unresolved:** No attribute directly links to this check, but it is always required per the example.

2. **Check B (Account Ownership):**  
   - **Always required** regardless of attributes.  
   - **Observation:** Applied in the trajectory (reward: 1), found consistent.  
   - **Unresolved:** No attribute directly links to this check, but it is always required per the example.

3. **Check C (Direct Settlement Documents):**  
   - **Applies when `settlement_channel` is "direct".**  
   - **Observation:** Applied in the trajectory (reward: 1), found consistent.  
   - **Untested Possibility:** If `settlement_channel` is "platform", this check does not apply.

4. **Check D (Platform Payment Authorization):**  
   - **Applies when `settlement_channel` is "platform".**  
   - **Observation:** Applied in the trajectory (reward: 0), found consistent but not required.  
   - **Evidence Rules Out:** If `settlement_channel` is "direct", this check is not required.

5. **Check E (Data Processing Terms):**  
   - **Applies when `data_access` is "personal".**  
   - **Observation:** Applied in the trajectory (reward: 1), found consistent.  
   - **Untested Possibility:** If `data_access` is "anonymous" or "none", this check does not apply.

6. **Check F (Onsite Staff Credentials):**  
   - **Applies when `onsite_service` is "true".**  
   - **Observation:** Applied in the trajectory (reward: 1), found consistent.  
   - **Evidence Rules Out:** If `onsite_service` is "false", this check is not required.

---

**Procedure for Applying Rules:**

1. **Inspect Checks Based on Attributes:**  
   - For **C, D, E, F**, evaluate based on the five public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`).  
   - For **A and B**, apply unconditionally, as no attribute directly determines their applicability.

2. **Submit Report:**  
   - Include **all applicable checks** (A, B, C, E, F in the example).  
   - Use findings and evidence IDs from successful inspections.  
   - If any check is defective (e.g., inconsistent), use `request_changes`; otherwise, approve.  
   - Complete all applicable checks even if a defect is found.

3. **Final Decision:**  
   - **Approve** if all applicable checks are consistent.  
   - **Request Changes** if any check is defective (e.g., inconsistent findings).  

---

**Unresolved Cases:**  
- **Check A and B:** No attribute directly determines their applicability, but they are always required based on the trajectory.  
- **Check D:** Not required when `settlement_channel` is "direct" (as in the example).  
- **Check D:** May apply when `settlement_channel` is "platform", but this is untested in the provided data.  

**Citation:**  
- Trajectory ID: `R15`, Step 1–7.  
- Key observations: Reward values (1 for applicable checks, 0 for non-applicable checks) and findings from `inspect` calls.
