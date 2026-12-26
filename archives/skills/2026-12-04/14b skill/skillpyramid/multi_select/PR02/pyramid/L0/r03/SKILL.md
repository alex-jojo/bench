---
name: multi-select-pr02-r03
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Applicability Rules (Based on Trajectory R03):**

1. **Check A (Entity Identity):**  
   - **Observation:** Applied (reward 1) when the applicant's name matched the credential name (`"S1"`).  
   - **Unresolved Conditions:** No direct attribute correlation (e.g., `data_access` is `"none"` here). May always apply or depend on other unobserved factors.  
   - **Untested Possibility:** Could be required for all applications.  
   - **Evidence Rules Out:** Not inapplicable due to `data_access` being `"none"` (as it still applied here).

2. **Check B (Account Ownership):**  
   - **Observation:** Applied (reward 1) when the applicant's entity ID matched the account owner's (`"U1"`).  
   - **Unresolved Conditions:** No clear attribute dependency (e.g., `supplier_tier` is `"standard"`). May always apply or depend on other factors.  
   - **Untested Possibility:** Could be required for all applications.  
   - **Evidence Rules Out:** Not inapplicable due to `data_access` being `"none"` (as it still applied here).

3. **Check C (Direct Settlement Documents):**  
   - **Observation:** Did not apply (reward 0) when `settlement_channel` was `"direct"`.  
   - **Inferred Rule:** Likely required only when `settlement_channel` is `"platform"`.  
   - **Untested Possibility:** Could apply if `settlement_region` is `"overseas"` (not tested here).  
   - **Evidence Rules Out:** Inapplicable for `settlement_channel` = `"direct"`.

4. **Check D (Platform Payment Authorization):**  
   - **Observation:** Did not apply (reward 0) when `settlement_channel` was `"direct"`.  
   - **Inferred Rule:** Likely required only when `settlement_channel` is `"platform"`.  
   - **Untested Possibility:** Could apply if `settlement_region` is `"overseas"` (not tested here).  
   - **Evidence Rules Out:** Inapplicable for `settlement_channel` = `"direct"`.

5. **Check E (Data Processing Terms):**  
   - **Observation:** Did not apply (reward 0) when `data_access` was `"none"`.  
   - **Inferred Rule:** Likely required only when `data_access` is `"anonymous"` or `"personal"`.  
   - **Untested Possibility:** Could apply if `supplier_tier` is `"premium"` (not tested here).  
   - **Evidence Rules Out:** Inapplicable for `data_access` = `"none"`.

6. **Check F (Onsite Staff Credentials):**  
   - **Observation:** Did not apply (reward 0) when `onsite_service` was `false`.  
   - **Inferred Rule:** Likely required only when `onsite_service` is `true`.  
   - **Untested Possibility:** Could apply if `supplier_tier` is `"premium"` (not tested here).  
   - **Evidence Rules Out:** Inapplicable for `onsite_service` = `false`.

---

### Procedure for Applying Rules

1. **Identify Attributes:** Use the application's `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, and `supplier_tier`.  
2. **Check Applicability:**  
   - **Check A/B:** Always inspect (no clear attribute dependency in this example).  
   - **Check C/D:** Apply only if `settlement_channel` is `"platform"`.  
   - **Check E:** Apply only if `data_access` is `"anonymous"` or `"personal"`.  
   - **Check F:** Apply only if `onsite_service` is `true`.  
3. **Submit Report:** Include all applicable checks with their `finding` and `evidence_id`.  
   - **Decision:** Use `approve` if all findings are `"consistent"`; otherwise, `request_changes`.  

---

### Notes
- **Unresolved Cases:** Rules for checks A/B require further data to confirm if they are always required or depend on other attributes.  
- **Single Example Limitation:** No definitive "always" or "never" rules can be derived from this trajectory alone.  
- **Cite Evidence:** Trajectory R03 (steps 1–6) confirms the above inferences.  

This skill must be validated with additional trajectories to confirm or refine the rules.
