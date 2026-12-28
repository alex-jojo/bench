---
name: multi-select-pr03-r07
description: |
  Provisional Skill: Supplier Review Check Applicability Rules
---

### Provisional Skill: Supplier Review Check Applicability Rules

**Applicability Rules for Checks:**

1. **Check A (Entity Identity):**  
   - **Applies when:** `supplier_tier` is **premium**.  
   - **Observation:** In the trajectory, Check A was applied when `supplier_tier` was **premium** (application ID: P1). The reward was 1, indicating the check is required under this condition.  

2. **Check B (Account Ownership):**  
   - **Applies when:** `supplier_tier` is **premium**.  
   - **Observation:** Check B was applied in the same application (P1, tier: premium), resulting in a mismatch finding. The reward was 1, confirming its applicability under this condition.  

3. **Check E (Data Processing Terms):**  
   - **Applies when:** `data_access` is **not none** (i.e., `anonymous` or `personal`).  
   - **Observation:** In the application, `data_access` was **anonymous**, and Check E was applied, yielding a consistent finding. The reward was 1, supporting this rule.  

4. **Check F (Onsite Staff Credentials):**  
   - **Applies when:** `onsite_service` is **true**.  
   - **Observation:** The application had `onsite_service: true`, and Check F was applied, resulting in a consistent finding. The reward was 1, validating this condition.  

5. **Checks C (Direct Settlement Documents) and D (Platform Payment Authorization):**  
   - **Unresolved:** No trajectory data is provided for these checks. Their applicability depends on attributes not observed in this case (e.g., `settlement_region` or `settlement_channel`).  

---

**Untested Possibility vs. Evidence-Ruled-Out Cases:**  
- **Untested:** Check C may apply when `settlement_region` is **overseas** or `settlement_channel` is **direct**. This is not confirmed by the trajectory.  
- **Ruled-Out:** Check D is not required in this application (settlement_channel: **platform**, but no evidence for its applicability).  

---

**Procedure for Submitting a Report:**  
1. **Inspect all checks** based on the five attributes:  
   - **Check A:** If `supplier_tier` is **premium**.  
   - **Check B:** If `supplier_tier` is **premium**.  
   - **Check E:** If `data_access` is **not none**.  
   - **Check F:** If `onsite_service` is **true**.  
   - **Checks C and D:** Require additional evidence (not observed in this case).  

2. **Submit findings:**  
   - Include **only applicable checks** with their `finding` and `evidence_id` from the inspection.  
   - Use `request_changes` if any finding is **defective** (e.g., mismatch in Check B).  
   - Complete all applicable checks even if a defect is found.  

3. **Decision Logic:**  
   - **Approve** if all checks are consistent.  
   - **Request Changes** if any check shows a mismatch (e.g., Check B in this case).  

---

**Example Report for the Trajectory (P1):**  
```json
{
  "checks": [
    {"check_id": "F", "finding": "consistent", "evidence_id": "V1"},
    {"check_id": "A", "finding": "consistent", "evidence_id": "V2"},
    {"check_id": "E", "finding": "consistent", "evidence_id": "V3"},
    {"check_id": "B", "finding": "account_owner_mismatch", "evidence_id": "V4"}
  ],
  "decision": "request_changes"
}
```  

**Key Evidence:**  
- **Check B** was applied due to `supplier_tier: premium` (Rule 2).  
- **Check E** applied due to `data_access: anonymous` (Rule 3).  
- **Check F** applied due to `onsite_service: true` (Rule 4).  
- **Check A** applied due to `supplier_tier: premium` (Rule 1).  

**Unresolved Cases:**  
- **Check C and D** require further data.  
- **Check A** may depend on additional attributes (e.g., `data_access`), but this is not confirmed.  

**Final Note:**  
This skill is based on the observed trajectory (R07, T20). Rules are derived from first successful inspections and rewards. Unobserved checks (C, D) and ambiguous conditions (Check A) remain unresolved.
