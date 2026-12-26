---
name: multi-select-pr07-r03
description: |
  Provisional Skill: Supplier Application Review Policy
---

### Provisional Skill: Supplier Application Review Policy

#### Applicability Rules (Based on Trajectory R03)

| Check ID | Applicability Condition | Evidence from Trajectory R03 |
|----------|--------------------------|------------------------------|
| **A** (Entity identity) | **Unresolved** | Applied in this case (reward=1), but no attributes (settlement_region, settlement_channel, data_access, onsite_service, supplier_tier) were explicitly linked to its applicability. No further evidence to determine dependency. |
| **B** (Account ownership) | **Unresolved** | Applied in this case (reward=1), but no attributes were identified as determining its applicability. The material fact (entity ID match) does not map to public attributes. |
| **C** (Direct settlement documents) | **`settlement_channel == "direct"`** | Applied (reward=1) when settlement_channel was "direct". The check was required for direct settlements. |
| **D** (Platform payment authorization) | **`settlement_channel == "platform"`** | Not applied (reward=0) in this case, as settlement_channel was "direct". The check is required only for platform settlements. |
| **E** (Data processing terms) | **`data_access == "personal"`** | Applied (reward=1) when data_access was "personal". The check is required when personal data access is granted. |
| **F** (Onsite staff credentials) | **`onsite_service == true`** | Not applied (reward=0) in this case, as onsite_service was false. The check is required only when onsite_service is true. |

---

#### Key Observations
- **Settlement Channel** drives checks **C** and **D** (direct vs. platform).
- **Data Access** level ("personal") triggers **E**.
- **Onsite Service** status (true/false) determines **F**.
- **A** and **B** lack attribute-based applicability rules in this data. Their conditions remain unresolved due to insufficient evidence.

---

#### Procedure for Applying Rules
1. **Check C**: If `settlement_channel == "direct"`, inspect. Otherwise, skip.
2. **Check D**: If `settlement_channel == "platform"`, inspect. Otherwise, skip.
3. **Check E**: If `data_access == "personal"`, inspect. Otherwise, skip.
4. **Check F**: If `onsite_service == true`, inspect. Otherwise, skip.
5. **Checks A and B**: No attribute-based rules inferred. These may be **always required** or depend on unobserved attributes. Further data is needed to resolve.

---

#### Report Submission
- Include checks **C**, **D**, **E**, **F** based on attribute conditions.
- Include **A** and **B** only if additional evidence (outside this trajectory) confirms their applicability.
- If any applicable check (e.g., **C**) has a **defective finding** (e.g., `valid_on_application_date == false`), submit `request_changes`. Otherwise, approve.

---

#### Unresolved Cases
- **A** and **B** require further inspection across multiple applications to determine their dependency on attributes (e.g., `supplier_tier`, `settlement_region`). Current data does not establish a rule.
