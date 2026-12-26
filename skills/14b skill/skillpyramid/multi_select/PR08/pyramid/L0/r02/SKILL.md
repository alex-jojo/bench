---
name: multi-select-pr08-r02
description: |
  Provisional Skill for Supplier Review in PR01_multi_v1
---

### Provisional Skill for Supplier Review in PR01_multi_v1

**Applicability Rules for Checks (Based on Trajectory R02):**

1. **Check A (Entity identity):**  
   - **Applicable when:** Always required (observed as applicable in this case, but no attributes directly linked; further data needed to confirm dependency).  
   - **Observation:** Reward = 1 (applicable) in R02, where `settlement_region` was `overseas`.  
   - **Unresolved:** No clear attribute dependency identified. May require confirmation with additional cases.

2. **Check B (Account ownership):**  
   - **Applicable when:** Always required (observed as applicable in this case, but no attributes directly linked; further data needed).  
   - **Observation:** Reward = 1 (applicable) in R02, where `data_access` was `anonymous`.  
   - **Unresolved:** No clear attribute dependency identified. May require confirmation with additional cases.

3. **Check C (Direct settlement documents):**  
   - **Applicable when:** `settlement_channel` is `direct`.  
   - **Observation:** Reward = 0 (inapplicable) in R02, where `settlement_channel` was `platform`.  
   - **Evidence:** Inapplicable when `settlement_channel` is not `direct`.

4. **Check D (Platform payment authorization):**  
   - **Applicable when:** `settlement_channel` is `platform`.  
   - **Observation:** Reward = 1 (applicable) in R02, where `settlement_channel` was `platform`.  
   - **Evidence:** Applicable when `settlement_channel` is `platform`.

5. **Check E (Data processing terms):**  
   - **Applicable when:** `data_access` is `anonymous` or `personal`.  
   - **Observation:** Reward = 1 (applicable) in R02, where `data_access` was `anonymous`.  
   - **Unresolved:** Not tested for `data_access` = `personal` (requires further data).

6. **Check F (Onsite staff credentials):**  
   - **Applicable when:** `onsite_service` is `true`.  
   - **Observation:** Reward = 0 (inapplicable) in R02, where `onsite_service` was `false`.  
   - **Evidence:** Inapplicable when `onsite_service` is `false`.

---

### Procedure for Applying Rules and Submitting Reports:

1. **Inspect Checks Based on Attributes:**  
   - Use the above rules to determine which checks are required for the current application.  
   - Example: If `settlement_channel` is `platform`, inspect **Check D**. If `onsite_service` is `true`, inspect **Check F**.

2. **Perform Inspections:**  
   - Call `inspect(application_id, check_id)` for each applicable check.  
   - Record `finding` and `evidence_id` from the tool response.

3. **Submit Report:**  
   - Use `submit_report(application_id, report)` with:  
     - `checks`: Array of objects with `check_id`, `finding`, and `evidence_id` for each applicable check.  
     - `decision`: `approve` if all findings are consistent; `request_changes` if any finding is defective (e.g., `account_owner_mismatch`).

4. **Handle Unresolved Cases:**  
   - If no attributes clearly trigger a check (e.g., **Check A** or **B**), defer to the observed applicability in this case (reward = 1) but note that further data is needed to confirm dependencies.

---

### Key Observations from R02:
- **Check C** was inapplicable because `settlement_channel` was `platform`.  
- **Check D** was applicable because `settlement_channel` was `platform`.  
- **Check F** was inapplicable because `onsite_service` was `false`.  
- **Check E** was applicable because `data_access` was `anonymous`.  

**Unresolved Cases:**  
- **Check A** and **Check B** require additional data to determine attribute dependencies.  
- **Check E** needs testing for `data_access` = `personal` to confirm applicability.  

This skill is provisional and should be refined with more trajectories.
