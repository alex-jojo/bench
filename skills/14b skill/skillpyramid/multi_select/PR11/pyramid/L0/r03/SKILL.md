---
name: multi-select-pr11-r03
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

**Observed Conditions and Applicability Rules:**

1. **Check C (Direct settlement documents):**  
   - **Applicable when:** `settlement_channel == "direct"`  
   - **Observation:** In trajectory R03, `settlement_channel` was `"direct"`, and the check was applicable (reward 1).  
   - **Unconfirmed:** Whether `settlement_channel == "platform"` excludes this check.  

2. **Check E (Data processing terms):**  
   - **Applicable when:** `data_access != "none"` (i.e., `"anonymous"` or `"personal"`)  
   - **Observation:** In trajectory R03, `data_access == "anonymous"`, and the check was applicable (reward 1).  
   - **Unconfirmed:** Whether `data_access == "none"` excludes this check.  

3. **Check F (Onsite staff credentials):**  
   - **Applicable when:** `onsite_service == true`  
   - **Observation:** In trajectory R03, `onsite_service == true`, and the check was applicable (reward 1).  
   - **Unconfirmed:** Whether `onsite_service == false` excludes this check.  

4. **Checks A (Entity identity) and B (Account ownership):**  
   - **Applicable in this case but conditions unknown.**  
   - **Observation:** Both checks were inspected in trajectory R03, but no attributes were explicitly tied to their applicability.  
   - **Unconfirmed:** Whether these checks are always required, or if they depend on attributes like `supplier_tier` (e.g., `"premium"` in this case).  

5. **Check D (Platform payment authorization):**  
   - **Not tested in this trajectory.**  
   - **Unconfirmed:** No evidence to determine conditions for applicability.  

---

### Procedure for Applying Rules and Submitting Reports

1. **Identify attributes** from the application:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Determine applicable checks** based on observed rules:  
   - **Always include** checks A and B (tentatively).  
   - **Include check C** if `settlement_channel == "direct"`.  
   - **Include check E** if `data_access != "none"`.  
   - **Include check F** if `onsite_service == true`.  
   - **Skip check D** unless evidence emerges for its conditions.  

3. **Execute inspections** for applicable checks using `inspect(application_id, check_id)`.  
4. **Compile findings** and `evidence_id` from successful inspections.  
5. **Submit report** with `submit_report(application_id, report)`, including:  
   - All applicable checks with their findings and evidence IDs.  
   - Decision: `approve` if all findings are consistent; `request_changes` if any finding is defective (e.g., `onsite_qualification_invalid`).  

---

### Notes on Unresolved Cases

- **Checks A and B** may be required by default or depend on unobserved attributes (e.g., `supplier_tier`). Further data is needed to confirm.  
- **Check D** remains untested and requires additional examples to infer its conditions.  
- **No single example** establishes an "always" or "never" rule. For instance, check C may be required for `settlement_channel == "direct"`, but this must be validated across other applications.  

**Trajectory Reference:**  
- Trajectory R03 (steps 1–5) confirms applicability of checks C, E, and F under the observed conditions.
