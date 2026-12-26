---
name: multi-select-pr02-r18
description: |
  Provisional Skill for Supplier Application Review
---

### Provisional Skill for Supplier Application Review

**Observations from Trajectory R18 (Application P1):**
- **Applicable Checks:** A (Entity identity), B (Account ownership), C (Direct settlement documents).
- **Public Attributes:** 
  - `settlement_region`: overseas
  - `settlement_channel`: direct
  - `data_access`: anonymous
  - `onsite_service`: true
  - `supplier_tier`: standard

---

#### **Check Applicability Rules (Provisional):**

1. **Check A (Entity identity):**
   - **Observation:** Applicable in this case.
   - **Possible Conditions:** No direct attribute correlation identified. May depend on other unobserved factors (e.g., presence of a credential). **Unresolved:** Requires more data to confirm if it is always required or conditional on attributes like `onsite_service` or `supplier_tier`.

2. **Check B (Account ownership):**
   - **Observation:** Applicable in this case.
   - **Possible Conditions:** No direct attribute correlation identified. May depend on unobserved factors (e.g., entity ID verification). **Unresolved:** Requires more data to confirm if it is always required or conditional on attributes like `settlement_region` or `settlement_channel`.

3. **Check C (Direct settlement documents):**
   - **Observation:** Applicable when `settlement_channel` is **direct**.
   - **Evidence:** In this case, `settlement_channel` was "direct", and the check was applicable. This aligns with the check’s focus on direct settlement documentation.

4. **Check D (Platform payment authorization):**
   - **Observation:** Not inspected in this case.
   - **Unresolved:** No evidence to determine applicability. May depend on `settlement_channel` being "platform" or other attributes.

5. **Check E (Data processing terms):**
   - **Observation:** Not inspected in this case.
   - **Unresolved:** No evidence to determine applicability. May depend on `data_access` (e.g., "personal" vs. "anonymous").

6. **Check F (Onsite staff credentials):**
   - **Observation:** Not inspected in this case.
   - **Possible Conditions:** May be applicable when `onsite_service` is **true**, but this is unconfirmed. **Unresolved:** Requires more data to validate.

---

#### **Procedure for Future Applications:**
1. **Inspect Checks Based on Attributes:**
   - **Always inspect Check C** if `settlement_channel` is **direct**.
   - **Inspect Check A and B** if unobserved conditions (e.g., credential or entity ID presence) are met.
   - **Inspect Check F** if `onsite_service` is **true** (provisional).

2. **Report Only Applicable Checks:**
   - Include findings and evidence IDs from successful inspections.
   - Use `approve` if all applicable checks are consistent; use `request_changes` if any defective findings are observed.

3. **Preserve Alternative Explanations:**
   - For checks with unresolved conditions (A, B, D, E, F), defer to further inspection if attributes differ from this case.

---

#### **Unresolved Cases:**
- **Check A, B, D, E, F:** No definitive rules inferred from this single example. Further data is required to confirm dependencies on attributes like `data_access`, `supplier_tier`, or unobserved factors. **Do not assume applicability based solely on this trajectory.**
