---
name: multi-select-pr07-r10
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Established Applicability Rules (from Trajectory R10):**

1. **Check A (Entity identity):**  
   - **Applicable when:** The supplier's name matches the credential name.  
   - **Observation:** In R10, `supplier_name` ("S1") matched the `credential_name` ("S1").  
   - **Evidence:** `evidence_id: V3` confirmed consistency.  
   - **Unresolved:** No dependency on public attributes is clear (supplier name is not a public attribute). This may always apply or depend on other factors not tested here.

2. **Check B (Account ownership):**  
   - **Applicable when:** The applicant’s entity ID matches the account owner’s entity ID.  
   - **Observation:** In R10, `applicant_entity_id` ("U1") matched `account_owner_entity_id` ("U1").  
   - **Evidence:** `evidence_id: V1` confirmed consistency.  
   - **Unresolved:** No explicit dependency on public attributes (e.g., `data_access` or `supplier_tier`) is confirmed. Could be always required or triggered by data access levels.

3. **Check E (Data processing terms):**  
   - **Applicable when:** `data_access` is "personal" and the required terms (purpose limitation, access control, deletion) are present.  
   - **Observation:** In R10, `data_access` was "personal," and all three terms were present.  
   - **Evidence:** `evidence_id: V2` confirmed consistency.  
   - **Unresolved:** Whether this applies only when `data_access` is "personal" or also for "anonymous" is untested.

---

**Untested Possibilities (from Trajectory R10):**

- **Check C (Direct settlement documents):**  
  - **Possibility:** May apply when `settlement_channel` is "direct" and `settlement_region` is "domestic" (as in R10).  
  - **Status:** Not inspected in this trajectory. No evidence to confirm or rule out.

- **Check D (Platform payment authorization):**  
  - **Possibility:** May apply when `settlement_channel` is "platform."  
  - **Status:** Not inspected in this trajectory. No evidence to confirm or rule out.

- **Check F (Onsite staff credentials):**  
  - **Possibility:** May apply when `onsite_service` is `true`.  
  - **Status:** Not inspected in this trajectory (R10 had `onsite_service: false`). No evidence to confirm or rule out.

---

**Policy Constraints:**

- Each check depends on **at most two** public attributes (e.g., `data_access`, `settlement_channel`, `supplier_tier`, etc.).  
- **No check is universally required** (e.g., Check A may not apply if names differ, but this was not tested here).  
- **Material defects** (e.g., missing terms in Check E) can still earn a reward of 1 if inspected, but the report must decide `approve` or `request_changes` based on findings.

---

**Procedure for Future Applications:**

1. **Inspect Check A** if the supplier’s name is provided (not confirmed by attributes, but always tested in this example).  
2. **Inspect Check B** if entity IDs are present (always tested here).  
3. **Inspect Check E** if `data_access` is "personal."  
4. **Inspect Checks C, D, F** based on:  
   - **C:** If `settlement_channel` is "direct."  
   - **D:** If `settlement_channel` is "platform."  
   - **F:** If `onsite_service` is `true`.  

**Decision Rule:**  
- Use `approve` if all applicable checks are "consistent."  
- Use `request_changes` if any applicable check is "defective."  

**Caveat:** This skill is provisional. Additional trajectories are needed to confirm dependencies for Checks C, D, and F, and to resolve ambiguities in Checks A and B.
