---
name: multi-select-pr12-r16
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### Applicability Rules from Observed Trajectory (R16)
1. **Check A (Entity identity):**  
   - **Observation:** Applied (reward=1) when `applicant_name == credential_name` (from `facts`).  
   - **Public Attributes:** No direct mapping to the five public attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier).  
   - **Unresolved Condition:** Cannot determine dependency on public attributes. May require further data to resolve.

2. **Check B (Account ownership):**  
   - **Observation:** Applied (reward=1) when `applicant_entity_id == account_owner_entity_id` (from `facts`).  
   - **Public Attributes:** No direct mapping to the five public attributes.  
   - **Unresolved Condition:** Cannot determine dependency on public attributes. May require further data to resolve.

3. **Check F (Onsite staff credentials):**  
   - **Observation:** Did not apply (reward=0) despite `onsite_service=true` and `data_access=none`.  
   - **Hypothesis:** May require `data_access=personal` for applicability (since `data_access=none` here).  
   - **Unresolved Condition:** Insufficient data to confirm dependency on `data_access` or other attributes.

4. **Checks C, D, E:**  
   - **Observation:** Not inspected in this trajectory. No evidence to determine applicability rules.

---

#### Procedure for Applying Rules
1. **Inspect Checks A and B:**  
   - Always inspect if `applicant_name`/`credential_name` or `applicant_entity_id`/`account_owner_entity_id` are present in the application.  
   - **Note:** These checks may not depend on public attributes (unresolved).

2. **Inspect Check F:**  
   - Only if `data_access=personal` (hypothesis based on this trajectory’s reward=0 when `data_access=none`).  
   - Confirm `onsite_service=true` is a prerequisite (observed in this case).

3. **Other Checks (C, D, E):**  
   - No applicable rules derived from this trajectory. Requires further data to infer dependencies.

---

#### Report Submission
- Include checks **A, B** (if applicable) and **F** (if `data_access=personal` and `onsite_service=true`).  
- Use findings and evidence IDs from inspections.  
- **Decision:** `approve` if all applicable checks are consistent; `request_changes` if any defective findings are observed.

---

#### Unresolved Cases
- **Check A/B:** No dependency on public attributes confirmed.  
- **Check F:** Hypothesized dependency on `data_access=personal` (unconfirmed).  
- **Checks C/D/E:** No evidence from this trajectory.  

**Cite:** Trajectory R16 (steps 1–4).
