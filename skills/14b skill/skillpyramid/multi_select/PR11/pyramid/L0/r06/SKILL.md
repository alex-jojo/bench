---
name: multi-select-pr11-r06
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Applicability Rules from Observed Trajectory (R06):**

1. **Check C (Direct settlement documents):**  
   - **Applies when:** `settlement_channel == "direct"`  
   - **Evidence:** In R06, `settlement_channel` was "direct", and the check was successfully inspected with a reward of 1. The check's purpose aligns with verifying direct payment documentation, confirming this dependency.

2. **Check A (Entity identity):**  
   - **Unresolved condition:** The check was applicable (reward 1) in R06, but the public attributes (`settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`) do not directly explain this. No clear attribute dependency inferred yet.  
   - **Observation:** The check was triggered, but the rule cannot be confirmed with the given data.

3. **Check B (Account ownership):**  
   - **Unresolved condition:** The check was applicable (reward 1) in R06, but no public attribute directly links to its activation. The `account_owner_entity_id` is not a public attribute, so its dependency remains unclear.

4. **Checks D, E, F:**  
   - **Unobserved:** No inspections occurred in R06, so no applicability rules can be inferred.

---

### Procedure for Applying Rules

1. **Inspect Check C** if `settlement_channel == "direct"`.  
   - Use `inspect(application_id, "C")` and include the result in the report.  
   - Example: In R06, `settlement_channel` was "direct", so Check C was required.

2. **Inspect Checks A and B** if their conditions are resolved in future data.  
   - For now, treat them as unresolved. If additional trajectories show dependencies (e.g., Check A on `data_access == "personal"`), update the rule.

3. **Ignore Checks D, E, F** unless new data indicates their activation based on attributes like `data_access` (for E) or `onsite_service` (for F).

4. **Submit Report:**  
   - Include only applicable checks with their findings and evidence IDs.  
   - If any applicable check has a defective finding (e.g., Check A’s `subject_identity_mismatch` in R06), set `decision: "request_changes"`.  
   - Example: R06’s report included Checks A, B, C with `request_changes` due to Check A’s defect.

---

### Unresolved Cases

- **Check A/B:** No public attribute dependency confirmed. Requires more data to determine conditions.  
- **Checks D/E/F:** No observations in R06. Their rules remain unknown.  

**Cite:** Trajectory R06 (steps 1–4) confirms Check C’s rule and partial applicability of A/B. No other trajectories provided.
