---
name: multi-select-pr04-r06
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### Applicability Rules (Based on Trajectory R06)
1. **Check A (Entity identity):**  
   - **Observation:** Reward = 1 (applicable).  
   - **Condition:** No clear dependency on attributes. May be **always required**, but this requires confirmation with additional examples.  
   - **Unresolved:** No attribute linkage identified; further data needed to confirm.

2. **Check B (Account ownership):**  
   - **Observation:** Reward = 1 (applicable).  
   - **Condition:** Applicable regardless of `data_access` (even when `data_access: none`).  
   - **Unresolved:** Policy may require this check **always**, but this conflicts with the assumption that checks depend on attributes. Further examples are needed to confirm.

3. **Check C (Direct settlement documents):**  
   - **Observation:** Reward = 0 (inapplicable).  
   - **Condition:** Inapplicable when `settlement_region: domestic` and `settlement_channel: direct`.  
   - **Unresolved:** May require `settlement_region: overseas` and `settlement_channel: direct` to be applicable. Not confirmed due to limited data.

4. **Check D (Platform payment authorization):**  
   - **Observation:** Reward = 0 (inapplicable).  
   - **Condition:** Inapplicable when `settlement_channel: direct`.  
   - **Rule:** Applicable only when `settlement_channel: platform`.

5. **Check E (Data processing terms):**  
   - **Observation:** Reward = 0 (inapplicable).  
   - **Condition:** Inapplicable when `data_access: none`.  
   - **Rule:** Applicable when `data_access: anonymous` or `data_access: personal`.

6. **Check F (Onsite staff credentials):**  
   - **Observation:** Reward = 0 (inapplicable).  
   - **Condition:** Inapplicable when `onsite_service: false`.  
   - **Rule:** Applicable only when `onsite_service: true`.

---

#### Procedure for Applying Rules
1. **Inspect each check** based on the inferred rules:  
   - Use `inspect(application_id, check_id)` for all checks.  
   - For **Check A**, inspect regardless of attributes (tentative rule).  
   - For **Check B**, inspect always (tentative rule).  
   - For **Check C**, inspect only if `settlement_region: overseas` and `settlement_channel: direct`.  
   - For **Check D**, inspect only if `settlement_channel: platform`.  
   - For **Check E**, inspect only if `data_access: anonymous` or `personal`.  
   - For **Check F**, inspect only if `onsite_service: true`.  

2. **Submit Report:**  
   - Include only checks with `finding: consistent` and `evidence_id`.  
   - If any check has `finding: defective`, set `decision: request_changes`.  
   - Example from R06:  
     ```json
     {
       "checks": [
         {"check_id": "B", "finding": "consistent", "evidence_id": "V2"}
       ],
       "decision": "approve"
     }
     ```

---

#### Unresolved Cases
- **Check A and B:** No attribute linkage confirmed; may be always required or depend on unobserved conditions.  
- **Check C:** Requires more examples to confirm dependency on `settlement_region`.  
- **Check B:** Conflicts with the policy’s requirement for attribute-based rules; further validation needed.  

**Cite:** Trajectory R06 (steps 1–7).
