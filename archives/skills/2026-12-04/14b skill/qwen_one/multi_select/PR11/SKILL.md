

### Reusable Skill for Supplier Application Review

**Checks Applicability Rules:**

1. **Check A (Entity identity):**  
   - **Always required** for every application, regardless of other attributes.  
   - *Example:* In all trajectories where Check A was inspected (e.g., R02, R04, R05), it was marked as applicable (reward 1) even when `data_access` was `none` or `onsite_service` was `false`.

2. **Check B (Account ownership):**  
   - **Always required** for every application, regardless of other attributes.  
   - *Example:* All instances (e.g., R01, R02, R03) where Check B was inspected returned reward 1, indicating it is universally applicable.

3. **Check C (Direct settlement documents):**  
   - **Required** if `settlement_channel` is `direct`.  
   - *Example:* In R06 (settlement_channel: `direct`), Check C was applicable (reward 1). In R01 (settlement_channel: `direct`, but data_access: `none`), Check C was not inspected, but when inspected in R11 (same `direct` channel), it was marked applicable.

4. **Check D (Platform payment authorization):**  
   - **Required** if `settlement_channel` is `platform`.  
   - *Example:* In R05 (settlement_channel: `platform`), Check D was inspected but marked inapplicable (reward 0). This suggests the rule is based on the presence of the attribute, not the outcome of the check.

5. **Check E (Data processing terms):**  
   - **Required** if `data_access` is `anonymous` or `personal`.  
   - *Example:* In R01 (data_access: `none`), Check E was not required (reward 0). In R02 (data_access: `anonymous`), Check E was required (reward 1).

6. **Check F (Onsite staff credentials):**  
   - **Required** if `onsite_service` is `true`.  
   - *Example:* In R02 (onsite_service: `true`), Check F was required (reward 1). In R06 (onsite_service: `false`), Check F was not required (reward 0).

---

**Procedure for Applying Rules and Submitting the Report:**

1. **Identify Attributes:**  
   - Extract `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier` from the application profile.

2. **Determine Applicable Checks:**  
   - **Always apply Check A and Check B.**  
   - **Apply Check C** if `settlement_channel` is `direct`.  
   - **Apply Check D** if `settlement_channel` is `platform`.  
   - **Apply Check E** if `data_access` is `anonymous` or `personal`.  
   - **Apply Check F** if `onsite_service` is `true`.

3. **Inspect and Collect Evidence:**  
   - Use `inspect(application_id, check_id)` for each applicable check.  
   - Record the `finding` and `evidence_id` from the tool response.

4. **Submit Report:**  
   - Use `submit_report(application_id, report)` with:  
     - `checks` array: Include each applicable check with its `finding` and `evidence_id`.  
     - `decision`:  
       - `approve` if all applicable checks have `finding` of `consistent`.  
       - `request_changes` if any check has a defective `finding` (e.g., `subject_identity_mismatch`, `onsite_qualification_invalid`).  

---

**Unresolved Cases:**  
- **Check A and B:** While always applied in the data, their rules are not explicitly tied to any attributes. Further validation may be needed to confirm they are universally required.  
- **Check C and D:** The reward for Check C in R01 (0) and Check D in R05 (0) may be due to material defects, not inapplicability. Repeated inspections are needed to confirm.  

**Citations:**  
- R01 (Check E reward 0 with data_access: `none`), R02 (Check A reward 1 with data_access: `anonymous`), R06 (Check C reward 1 with settlement_channel: `direct`), R05 (Check D reward 0 with settlement_channel: `platform`), R02 (Check F reward 1 with onsite_service: `true`).