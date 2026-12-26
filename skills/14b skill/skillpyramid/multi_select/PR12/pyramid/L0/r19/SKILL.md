---
name: multi-select-pr12-r19
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Applicability Rules Inferred from Trajectory R19:**

1. **Check C (Direct settlement documents):**  
   - **Applies when:** `settlement_channel` is **direct**.  
   - **Observation:** In R19, `settlement_channel` was "direct", and the first inspection of check C earned a **reward of 1** (indicating applicability). The material was valid, and the finding was "consistent".  
   - **Unresolved:** No evidence of inapplicability when `settlement_channel` is "platform".

2. **Check E (Data processing terms):**  
   - **Does not apply when:** `data_access` is **none**.  
   - **Observation:** In R19, `data_access` was "none", and the first inspection of check E earned a **reward of 0** (indicating inapplicability). The check was not included in the final report.  
   - **Unresolved:** No evidence of applicability when `data_access` is "anonymous" or "personal".

3. **Check A (Entity identity):**  
   - **Applies when:** Unclear from this trajectory.  
   - **Observation:** The first inspection of check A earned a **reward of 1** (indicating applicability), but no attributes directly correlate with this result. The `supplier_name` matched the credential, but this is not a public attribute.  
   - **Unresolved:** Cannot determine dependency on attributes without further data.

4. **Other Checks (B, D, F):**  
   - **No observations:** None of these checks were inspected in R19. Their applicability rules remain **unresolved**.

---

**Procedure for Applying Rules and Submitting a Report:**

1. **Inspect checks based on attribute conditions:**  
   - For **check C**, inspect if `settlement_channel` is "direct".  
   - For **check E**, skip if `data_access` is "none".  
   - For **check A**, inspect if other attributes (e.g., `supplier_tier`) suggest applicability (requires further data).  

2. **Include only applicable checks in the report:**  
   - Use findings and evidence IDs from successful inspections.  
   - If any applicable check has a **defective finding**, submit `request_changes`.  

3. **Submit the report:**  
   - Use `submit_report(application_id, report)` with the collected checks and decision.  

---

**Unresolved Cases:**  
- **Check A** and **checks B, D, F** require additional trajectories to determine their attribute dependencies.  
- **Check E** may apply when `data_access` is "personal" or "anonymous", but this is unconfirmed.  

**Citations:**  
- Trajectory R19, steps 1–4 (checks C, E, A).
