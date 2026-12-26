---
name: multi-select-pr04-r08
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules from Observed Trajectory (R08)**

**Check A (Entity identity):**  
- **Observation:** Applied successfully in this case (reward = 1).  
- **Conditions:** No explicit attributes tied to this check in the example. Supplier name (`supplier_name`) matches credential name (`credential_name`), but this is not one of the five public attributes.  
- **Unresolved:** Cannot confirm if this check is always required or conditional. Requires further data to determine dependency on attributes.  

**Check B (Account ownership):**  
- **Observation:** Applied successfully (reward = 1).  
- **Conditions:** No public attributes explicitly tied to this check in the example. The check compares `applicant_entity_id` with `account_owner_entity_id`, which are not part of the five public attributes.  
- **Unresolved:** Applicability conditions are unknown. May be always required or dependent on unobserved attributes.  

**Check C (Direct settlement documents):**  
- **Observation:** Not inspected in this trajectory.  
- **Conditions:** Application has `settlement_channel = direct`, but no evidence confirms if this check is required for `direct` or `platform` channels.  
- **Untested Possibility:** Could be required for `settlement_channel = direct`.  
- **Ruled Out:** No evidence suggests it is required for `settlement_channel = platform` in this case.  

**Check D (Platform payment authorization):**  
- **Observation:** Not inspected in this trajectory.  
- **Conditions:** Application has `settlement_channel = direct`, so this check (for `platform` payments) is not triggered here.  
- **Untested Possibility:** May be required for `settlement_channel = platform`.  
- **Ruled Out:** Not required for `settlement_channel = direct` in this case.  

**Check E (Data processing terms):**  
- **Observation:** Not inspected in this trajectory.  
- **Conditions:** Application has `data_access = none`, so this check (for `anonymous` or `personal` data access) may not apply.  
- **Untested Possibility:** Could be required for `data_access = anonymous` or `personal`.  
- **Ruled Out:** Not required for `data_access = none` in this case.  

**Check F (Onsite staff credentials):**  
- **Observation:** Applied successfully (reward = 1).  
- **Conditions:** Application has `onsite_service = true`.  
- **Established Rule:** **Check F is required when `onsite_service = true`.**  
- **Evidence:** Trajectory R08 (step 2): `onsite_service = true` → check F applied and passed.  

---

#### **Procedure for Applying Rules**

1. **Check F:**  
   - **Condition:** If `onsite_service = true`, inspect check F.  
   - **Action:** Use `inspect(application_id, "F")` and include findings in the report.  

2. **Other Checks (A, B, C, D, E):**  
   - **No explicit conditions** are confirmed from this trajectory.  
   - **Default Action:** Inspect all checks (A–F) unless specific rules are inferred from additional data.  

3. **Report Submission:**  
   - Include all checks with findings and evidence IDs from successful inspections.  
   - **Decision:** `approve` if all applicable checks are consistent; `request_changes` if any defective findings are observed.  

---

#### **Unresolved Cases**  
- **Checks A and B:** No public attributes explicitly trigger them. Further data is needed to determine their conditions.  
- **Checks C, D, E:** Applicability depends on `settlement_channel` or `data_access`, but no inspections in this trajectory confirm their rules.  

**Cite:** Trajectory R08 (steps 1–3) for confirmed rules and observations.
