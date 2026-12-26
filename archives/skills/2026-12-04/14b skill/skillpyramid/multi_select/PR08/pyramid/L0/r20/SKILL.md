---
name: multi-select-pr08-r20
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

#### **Applicability Rules (Based on Trajectory R20)**

1. **Check A (Entity identity):**  
   - **Observations:** Applied in R20 where `supplier_name` matched `credential_name`.  
   - **Rule:** Likely **always required** (no attributes explicitly tied), but **untested** in this case.  
   - **Unresolved:** No evidence of conditional applicability; further data needed to confirm if this is a universal requirement.

2. **Check B (Account ownership):**  
   - **Observations:** Applied in R20 where `applicant_entity_id` matched `account_owner_entity_id`.  
   - **Rule:** **Possibly required when `supplier_tier` is "premium"** (as in R20).  
   - **Unresolved:** No other attributes (e.g., `data_access`) are confirmed to influence this check; alternative conditions (e.g., `onsite_service`) remain untested.

3. **Check C (Direct settlement documents):**  
   - **Observations:** Applied in R20 where `settlement_channel` was "direct".  
   - **Rule:** **Required when `settlement_channel` is "direct"**.  
   - **Evidence:** Valid inspection (reward=1) confirmed applicability under this condition.  
   - **Unresolved:** No evidence for other conditions (e.g., "platform" channel).

4. **Check D (Platform payment authorization):**  
   - **Observations:** Not inspected in R20 (no call made).  
   - **Rule:** **Possibly required when `settlement_channel` is "platform"** (inverse of Check C).  
   - **Unresolved:** No evidence in this trajectory; remains untested.

5. **Check E (Data processing terms):**  
   - **Observations:** Applied in R20 where `data_access` was "personal".  
   - **Rule:** **Required when `data_access` is "personal"**.  
   - **Evidence:** Valid inspection (reward=1) confirmed applicability under this condition.  
   - **Unresolved:** No evidence for "anonymous" or "none" data access cases.

6. **Check F (Onsite staff credentials):**  
   - **Observations:** Not inspected in R20 (no call made).  
   - **Rule:** **Possibly required when `onsite_service` is true** (inverse of R20's `onsite_service`=false).  
   - **Unresolved:** No evidence in this trajectory; remains untested.

---

#### **Procedure for Applying Rules**

1. **Identify Attributes:**  
   For the current application, extract:  
   - `settlement_region`, `settlement_channel`, `data_access`, `onsite_service`, `supplier_tier`.

2. **Select Applicable Checks:**  
   - **Check C:** If `settlement_channel` is "direct".  
   - **Check E:** If `data_access` is "personal".  
   - **Check B:** If `supplier_tier` is "premium" (provisional).  
   - **Check A:** Always inspect (provisional).  
   - **Check D/F:** Skip unless `settlement_channel` is "platform" or `onsite_service` is true (untested).

3. **Inspect and Submit:**  
   - Call `inspect` for each applicable check.  
   - Include findings and evidence IDs in the report.  
   - Submit with `submit_report` using `approve` if all findings are "consistent"; otherwise, `request_changes`.

---

#### **Notes**
- **R20** confirms Check C and E are required under their respective conditions.  
- **Check A and B** require further validation to determine if they are always or conditionally required.  
- **Check D and F** remain untested in this trajectory; their rules are inferred as inverses of C and E but lack confirmation.  
- **No attribute combinations** (e.g., `supplier_tier` + `data_access`) are resolved due to limited data.
