---
name: multi-select-pr09-r14
description: |
  Provisional Skill for Supplier Review Checks
---

### Provisional Skill for Supplier Review Checks

#### **Applicability Rules (Based on Trajectory R14)**

| Check ID | Applicability Conditions | Observations | Evidence |
|----------|--------------------------|--------------|----------|
| **A** (Entity identity) | **Always required**? | Applied in this case (reward=1). Finding: `subject_identity_mismatch`. | No attribute dependency inferred. Single example cannot confirm "always" rule. |
| **B** (Account ownership) | **Unknown** (requires more data). | Applied (reward=1). Finding: `consistent`. | Attributes: `applicant_entity_id` and `account_owner_entity_id` matched. No clear attribute dependency. |
| **C** (Direct settlement documents) | `settlement_channel = "direct" AND settlement_region = "domestic"` | **Not applicable** in this case (reward=0). `settlement_region = "overseas"`. | Material was valid (`issuer_verified`, `valid_on_application_date`), but check was inapplicable. |
| **D** (Platform payment authorization) | `settlement_channel = "platform"` | **Not applicable** in this case (reward=0). `settlement_channel = "direct"`. | No inspection needed for direct payments. |
| **E** (Data processing terms) | `data_access = "personal"` | **Applicable** (reward=1). Terms present: `purpose_limitation`, `access_control`, `deletion`. | Required for personal data access. |
| **F** (Onsite staff credentials) | `onsite_service = true` | **Applicable** (reward=1). `employer_entity_id` matched, `qualification_valid = true`. | Required when onsite service is provided. |

---

#### **Untested vs. Ruled-Out Possibilities**
- **Untested**: 
  - Check B's dependency on attributes (e.g., `supplier_tier`, `data_access`) is unconfirmed. 
  - Check A's "always required" status needs more data.
- **Ruled Out**:
  - Check C applies **only if** `settlement_region = "domestic"` (not applicable here).
  - Check D applies **only if** `settlement_channel = "platform"` (not applicable here).

---

#### **Procedure for Applying Rules**
1. **Inspect checks based on attributes**:
   - **E** and **F** are required if `data_access = "personal"` or `onsite_service = true`.
   - **C** and **D** are skipped if `settlement_channel = "direct"`.
2. **For untested checks (A, B)**:
   - Perform inspections to gather evidence, but note that single examples cannot confirm universal rules.
3. **Submit report**:
   - Include findings for **E** and **F** (applicable here).
   - Include **A** (even with a defect) and **B** (if applicable in other cases).
   - Use `request_changes` if any finding is defective (e.g., **A** in this case).

---

#### **Unresolved Cases**
- **Check A**: Cannot confirm if always required or conditional.
- **Check B**: No attribute dependency inferred from this example.

**Trajectory Reference**: R14, steps 1–7.
